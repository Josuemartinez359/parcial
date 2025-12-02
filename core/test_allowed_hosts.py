import importlib
import os
import unittest


class AllowedHostsSettingsTest(unittest.TestCase):
    def setUp(self):
        # Keep a copy of original env so we can restore later
        self._orig_env = dict(os.environ)

    def tearDown(self):
        # Restore environment and reload the settings module
        os.environ.clear()
        os.environ.update(self._orig_env)
        importlib.reload(importlib.import_module('mysite.settings'))

    def test_explicit_allowed_hosts_env(self):
        os.environ['ALLOWED_HOSTS'] = 'a.example.com,b.example.com'
        settings = importlib.reload(importlib.import_module('mysite.settings'))
        self.assertEqual(settings.ALLOWED_HOSTS, ['a.example.com', 'b.example.com'])

    def test_render_external_hostname_fallback(self):
        # ensure ALLOWED_HOSTS is not set and RENDER_EXTERNAL_HOSTNAME exists
        os.environ.pop('ALLOWED_HOSTS', None)
        os.environ['RENDER_EXTERNAL_HOSTNAME'] = 'my-app.onrender.com'
        settings = importlib.reload(importlib.import_module('mysite.settings'))
        # Should include the render host and also default localhost values
        self.assertIn('my-app.onrender.com', settings.ALLOWED_HOSTS)
        self.assertIn('localhost', settings.ALLOWED_HOSTS)


if __name__ == '__main__':
    unittest.main()
