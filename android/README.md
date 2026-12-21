# Android packaging

The app is packaged by [Buildozer](https://buildozer.readthedocs.io), configured in [`buildozer.spec`](../buildozer.spec).

- `application_attributes.txt` is inserted into the `<application>` tag of the manifest. Apps that target Android 16 no longer receive back button key events unless they opt out of predictive back, and Kivy relies on those events.

## Making a release

1. Raise `__version__` in [`quater/__init__.py`](../quater/__init__.py). Google Play only accepts an update if its version is higher.
2. Publish a GitHub release. The `Release` workflow attaches a signed `.apk` (to install on a phone) and `.aab` (to upload to Google Play).

To try the build without publishing, start the `Release` workflow by hand from the Actions tab.

## Signing key (one-time setup)

Android only accepts an update that is signed with the same key as the installed app. Without a stored key, the workflow signs with a temporary one, and users must uninstall the app before each update.

Create a key and keep a backup of it somewhere safe:

```bash
keytool -genkeypair -keystore quater.keystore -storetype PKCS12 -alias quater \
  -keyalg RSA -keysize 4096 -validity 10000
base64 -w 0 quater.keystore > quater.keystore.txt
```

Then add two repository secrets under *Settings → Secrets and variables → Actions*:

| Secret | Value |
|---|---|
| `KEYSTORE_BASE64` | the contents of `quater.keystore.txt` |
| `KEYSTORE_PWD` | the password you chose |

Never commit the keystore.
