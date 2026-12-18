"""Checks for the config-d mod: the AWS CLI reads every file in ~/.aws/config.d/ as part of ~/.aws/config.

Runs the real `aws` command in a temporary HOME with fake profiles; no network, no real credentials.
  python3 configd.py configd   the new behaviour
  python3 configd.py stock     what must not change (no config.d folder, writing with `aws configure set`)
The command is $AWS_BIN, or .apex/venv/bin/aws in the app's folder.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AWS = os.environ.get('AWS_BIN') or str(Path.cwd() / '.apex' / 'venv' / 'bin' / 'aws')
FAKE_KEY = 'fake-key-id-for-the-config-d-check'
FAKE_SECRET = 'fake-secret-for-the-config-d-check'


def fail(msg):
    print('FAIL: ' + msg)
    sys.exit(1)


def ok(msg):
    print('ok: ' + msg)


class Home:
    def __init__(self):
        self.root = Path(tempfile.mkdtemp(prefix='configd-'))
        self.aws = self.root / '.aws'
        self.aws.mkdir()

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def run(self, *args, env_extra=None, expect_ok=True):
        env = {k: v for k, v in os.environ.items() if not k.startswith('AWS_')}
        env.update(HOME=str(self.root), USERPROFILE=str(self.root), AWS_PAGER='', AWS_EC2_METADATA_DISABLED='true')
        env.update(env_extra or {})
        r = subprocess.run([AWS, *args], env=env, capture_output=True, text=True, timeout=120)
        if expect_ok and r.returncode != 0:
            fail(f"aws {' '.join(args)} exited {r.returncode}: {r.stderr.strip()[:400]}")
        return r

    def profiles(self, **kw):
        return set(self.run('configure', 'list-profiles', **kw).stdout.split())

    def get(self, key, profile, **kw):
        return self.run('configure', 'get', key, '--profile', profile, **kw).stdout.strip()

    def close(self):
        shutil.rmtree(self.root, ignore_errors=True)


MAIN = """[default]
region = eu-west-1

[sso-session corp]
sso_region = us-east-1
sso_start_url = https://corp.example.com/start

[profile main]
region = us-east-1

[profile both]
region = from-main-config
"""

ACME = """[profile acme-dev]
region = eu-central-1
sso_session = acme
sso_account_id = 111111111111
sso_role_name = Dev

[sso-session acme]
sso_region = eu-west-2
sso_start_url = https://acme.example.com/start

[profile both]
region = from-config-d
"""

KEYS = f"""[profile keys]
aws_access_key_id = {FAKE_KEY}
aws_secret_access_key = {FAKE_SECRET}
region = ap-southeast-2

[profile acme-dev]
region = loses-to-the-earlier-file
"""


def configd():
    h = Home()
    try:
        h.write('.aws/config', MAIN)
        h.write('.aws/config.d/10-acme', ACME)
        h.write('.aws/config.d/20-keys', KEYS)
        h.write('.aws/config.d/.hidden', '[profile hidden]\nregion = x\n')
        h.write('.aws/config.d/30-old~', '[profile editor-backup]\nregion = x\n')
        h.write('.aws/config.d/sub/40-nested', '[profile nested]\nregion = x\n')

        got = h.profiles()
        want = {'default', 'main', 'both', 'acme-dev', 'keys'}
        if not want <= got:
            fail(f'list-profiles shows {sorted(got)}, missing {sorted(want - got)}')
        ok(f'list-profiles shows the profiles from config.d: {sorted(got)}')
        extra = got & {'hidden', 'editor-backup', 'nested'}
        if extra:
            fail(f'hidden files, editor backups and subfolders must be skipped, but saw {sorted(extra)}')
        ok('hidden files, files ending in ~ and subfolders are skipped')

        if (v := h.get('region', 'acme-dev')) != 'eu-central-1':
            fail(f'region of acme-dev is {v!r}, expected eu-central-1 from 10-acme (the first file by name wins)')
        ok('a profile in two config.d files: the first file by name wins')
        if (v := h.get('region', 'both')) != 'from-main-config':
            fail(f'region of both is {v!r}, expected from-main-config (~/.aws/config wins over config.d)')
        ok('~/.aws/config wins over config.d')
        if (v := h.get('sso_session', 'acme-dev')) != 'acme':
            fail(f'sso_session of acme-dev is {v!r}')
        if (v := h.get('region', 'default')) != 'eu-west-1':
            fail(f'the default profile changed: {v!r}')
        ok('settings from config.d and from ~/.aws/config are both read')

        # an SSO profile whose sso-session section is in a config.d file, while ~/.aws/config has its own
        # sso-session: the CLI must find the session and stop only at the missing sign-in token (no network)
        r = h.run('sts', 'get-caller-identity', '--profile', 'acme-dev', expect_ok=False)
        if 'Token for acme does not exist' not in r.stderr:
            fail('the sso-session in config.d was not found: ' + r.stderr.strip()[-300:])
        ok('an [sso-session] in a config.d file is found, next to one in ~/.aws/config')

        r = h.run('configure', 'export-credentials', '--profile', 'keys', '--format', 'env')
        if FAKE_KEY not in r.stdout:
            fail('keys in a config.d file are not used as credentials: ' + r.stdout[:200] + r.stderr[:200])
        ok('access keys in a config.d file work as credentials (export-credentials)')

        # AWS_CONFIG_FILE moves the folder with it: <file>.d
        h.write('other/conf', '[profile elsewhere-main]\nregion = sa-east-1\n')
        h.write('other/conf.d/team', '[profile elsewhere-team]\nregion = ca-central-1\n')
        env = {'AWS_CONFIG_FILE': str(h.root / 'other' / 'conf')}
        got = h.profiles(env_extra=env)
        if not {'elsewhere-main', 'elsewhere-team'} <= got or 'acme-dev' in got:
            fail(f'with AWS_CONFIG_FILE, list-profiles shows {sorted(got)}')
        ok('with AWS_CONFIG_FILE=/x/conf the folder is /x/conf.d')

        # only config.d, no ~/.aws/config at all
        (h.aws / 'config').unlink()
        got = h.profiles()
        if not {'acme-dev', 'keys'} <= got:
            fail(f'without ~/.aws/config, list-profiles shows {sorted(got)}')
        if (v := h.get('region', 'keys')) != 'ap-southeast-2':
            fail(f'without ~/.aws/config, region of keys is {v!r}')
        ok('config.d works without a ~/.aws/config file')
        print('OK: profiles and settings in ~/.aws/config.d are read as part of ~/.aws/config')
    finally:
        h.close()


def stock():
    h = Home()
    try:
        h.write('.aws/config', MAIN)
        got = h.profiles()
        if got != {'default', 'main', 'both'}:
            fail(f'without config.d, list-profiles shows {sorted(got)}')
        if (v := h.get('region', 'both')) != 'from-main-config':
            fail(f'without config.d, region of both is {v!r}')
        r = h.run('configure', 'get', 'region', '--profile', 'nope', expect_ok=False)
        if r.returncode == 0:
            fail('an unknown profile should still be an error')
        ok('without a config.d folder nothing changes')

        h.write('.aws/config.d', '[profile not-a-folder]\nregion = x\n')
        got = h.profiles()
        if 'not-a-folder' in got or 'main' not in got:
            fail(f'a FILE named config.d must be ignored; list-profiles shows {sorted(got)}')
        (h.aws / 'config.d').unlink()
        ok('a file (not a folder) named config.d is ignored')

        h.write('.aws/config.d/team', '[profile team]\nregion = x\n')
        h.run('configure', 'set', 'region', 'us-west-2', '--profile', 'written')
        if 'written' not in (h.aws / 'config').read_text():
            fail('aws configure set did not write to ~/.aws/config')
        if 'written' in (h.aws / 'config.d' / 'team').read_text():
            fail('aws configure set wrote into a config.d file')
        ok('aws configure set still writes to ~/.aws/config only')
        print('OK: nothing changes without the folder, and writing stays in ~/.aws/config')
    finally:
        h.close()


if __name__ == '__main__':
    {'configd': configd, 'stock': stock}[sys.argv[1]]()
