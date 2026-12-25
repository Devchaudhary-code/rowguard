# Text formats

Set `"format": "digits"` on a text field to retain leading zeroes while
requiring ASCII digits. Set `required` separately. Empty optional values skip
format checks. Patterns match the entire value without normalization.

These are syntax checks. They do not verify assignment, ownership, country
membership or check digits. Inference never selects a format automatically.

| Name | Accepted shape | Example |
| --- | --- | --- |
| digits | One or more ASCII digits | 007 |
| postal_de | Five-digit German postal codes | 01067 |
| zip_us | US ZIP and ZIP+4 codes | 02108 |
| postal_ca | Uppercase Canadian postal codes with a space | K1A 0B1 |
| country2 | Two uppercase country letters | DE |
| country3 | Three uppercase country letters | DEU |
| currency | Three uppercase currency letters | EUR |
| airport | Three-letter uppercase airport locations | MUC |
| sku | Stock codes up to 64 characters | AC-123.x |
| slug | Lowercase hyphenated slugs | new-item-2 |
| uuid | Hyphenated UUID strings | 123e4567-e89b-12d3-a456-426614174000 |
| hex_color | Six-digit RGB colors | #123AbC |
| month | Year and month periods | 2026-01 |
| quarter | Quarterly reporting periods | 2026-Q3 |
| time_hm | 24-hour times to minutes | 00:00 |
| time_hms | 24-hour times to seconds | 12:30:59 |
| ean13 | Thirteen-digit barcode strings | 4006381333931 |
| upc_a | Twelve-digit product codes | 036000291452 |
| gtin14 | Fourteen-digit shipping identifiers | 00012345678905 |
| container | Freight container identifiers | ABCU1234567 |
| vin | Uppercase VIN strings without I O or Q | 1HGCM82633A004352 |
| language | Lowercase language pairs with an optional region | en-GB |
| mac | Colon-separated hardware addresses | 02:00:00:aa:bb:cc |
| revision | Three numeric version components | 1.12.0 |
| extension | Lowercase file extensions without a dot | csv |
| ticket | Project tickets with positive sequence numbers | OPS-17 |
