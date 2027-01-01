# QR code

An address or a text for the camera of a phone.

## Address

Dark on light is read most reliably, in every theme.

```html
<wa-qr-code value="https://cprima-resources.github.io/pages-template/" label="Address of this website" fill="#073642" background="#ffffff"></wa-qr-code>
```

## Size and round corners

```html
<wa-qr-code value="Hello" label="Hello, small" size="80" fill="#073642" background="#ffffff"></wa-qr-code>
<wa-qr-code value="Hello" label="Hello, round" radius="0.5" fill="#19608f" background="#ffffff" error-correction="H"></wa-qr-code>
```

## Attributes of `<wa-qr-code>`

- `value` (text): The QR code's value.
- `label` (text): The label for assistive devices to announce.
- `size` (number, standard 128): The size of the QR code, in pixels.
- `fill` (text): The fill color.
- `background` (text): The background color.
- `radius` (number, standard 0): The edge radius of each module.
- `error-correction` (L | M | Q | H, standard H): The level of error correction to use.
- `image` (text): The URL of an image, such as a logo, to draw in the center of the QR code.
- `image-background` (text): The color drawn behind the image.
- `image-coverage` (number): How much of the QR code the image may cover, from 0 to 1.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/qr-code
