# App IDs and signing keys

## Do I need these values?

Usually not. Choose the app that owns your account, then choose its server region and registration country. The integration selects a known app profile automatically. Your app profile is separate from the litter box model, its Wi-Fi password, and your account password.

You need to enter custom values only when the app that created your account is not represented by a built-in profile. The setup form labels these fields **App ID**, **Server URL**, and **App signing key**. Use the values for the same app and region; mixing values from different apps can make the server reject login.

## Where to get a custom profile

Use this order:

1. Ask the app or device vendor for the supported server URL, App ID, signing key, product profile, and whether an area code is required.
2. If you already have an app copy that you are authorized to inspect, its package may contain the App ID or fetch app configuration from its service. This can vary by app version and region. The [legacy FurryTail notes](FURRYTAIL_LEGACY.md) document one observed configuration path, not a general vendor interface.
3. If you cannot verify the full profile, stop and ask the vendor or app maintainer. Do not guess a key, copy one from another brand, or use a profile from a different region.

The product selection may be supplied by the chosen provider profile rather than requested as a separate field. For example, the tested legacy FurryTail setup uses the AIR PET / AIRROBO profile. Follow the provider-specific notes rather than adding a product value to an unrelated field.

## Keep profile values private

Treat an App signing key as sensitive configuration. Do not add App IDs or keys to this repository, an issue, a pull request, a screenshot, or shared logs. Do not include the APK or private packet captures in support requests. Store custom values in Home Assistant's integration configuration and redact them before sharing any diagnostic material.

The source and licensing scope of values bundled with the integration are documented separately in [APP_SCHLUESSEL.md](APP_SCHLUESSEL.md). A value being visible in an app package or public repository does not by itself establish permission to reuse it.
