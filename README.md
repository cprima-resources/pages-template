# pages-template

A small website that uses the shared themes, icons and components of
[web-assets](https://github.com/cprima-resources/web-assets). It is two things:

- **Demo:** <https://cprima-resources.github.io/pages-template/> checks in the visitor's browser that everything loads
  from `assets.cprima.net`, and shows the result.
- **Template** for new websites.

## Make a website from it

1. On GitHub: "Use this template", then "Create a new repository". On the free plan it has to be public.
2. Name its branch `exploration`, or change the name in `.github/workflows/pages.yml`.
3. Switch Pages on: Settings, Pages, Source: "GitHub Actions". Then run the workflow "Publish site" once by hand.
4. Change `public/index.html`, and the website's own theme in `public/theme.css`. Delete `public/checks.js` and the part
   "Checks" of the page if they are not wanted.

## With a domain of its own

**Keep this order.** Otherwise GitHub may remember for up to an hour that the domain does not exist.

1. Where the domain is managed: a record of type `CNAME` from the name to `<owner>.github.io`.
2. Wait until it is found: `nslookup -type=CNAME <name> 1.1.1.1`
3. On GitHub: Settings, Pages, Custom domain.
4. When the certificate is there, switch on "Enforce HTTPS", and check that the domain is still entered.

Licence: [Apache 2.0](LICENSE).
