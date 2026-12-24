# joshuaediale.com: temporary copy

A stand-in copy of the Hostinger site, taken 24 December 2026. It keeps joshuaediale.com online between the Hostinger plan ending (8 January 2027) and the return to Hostinger (planned by the end of January 2027).

Test address: https://joshmovies.github.io/website/

- Every page, image and font is stored here. Nothing loads from Hostinger.
- `site.js` runs the phone menu, the YouTube player and the contact form. The form opens WhatsApp with the message filled in.
- `tools/` holds the script that made the copy.

## Go live (by 7 January 2027)

1. In the repo's Settings > Pages, set the custom domain to `joshuaediale.com`.
2. In Hostinger > Domains > DNS, change only the records for `@` and `www`. Write down the old values first.
   - `@` A records: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - `www` CNAME: joshmovies.github.io
3. Leave `blog`, `jcos`, MX, SPF, DKIM and the nameservers alone.
4. Turn on Enforce HTTPS once GitHub has made the certificate.

## Return to Hostinger

1. Renew the hosting plan. Hostinger restores an expired plan only within 30 days of 8 January, so 7 February 2027 is the last day. Email is not part of that restore.
2. Remove the custom domain in Settings > Pages.
3. Put the old `@` and `www` records back.
