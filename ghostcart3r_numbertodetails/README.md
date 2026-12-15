# GhostCART3R-NumberToDetails

Phone number dile details ber korar tool — country, carrier/operator, area, timezone, number valid kina, spam report, Google dorks.

#### Version 1.0.0
#### Developer: GHOST CART3R

- Telegram: [@GhostCART3R](https://t.me/GhostCART3R)
- Facebook: https://www.facebook.com/GhostCART3R
- GitHub: https://github.com/GhostCART3R

## Install in Termux

```bash
pkg update -y && pkg install -y git python
git clone https://github.com/GhostCART3R/GhostCART3R-NumberToDetails.git
cd GhostCART3R-NumberToDetails
pip install .
```

## Usage

Number info:
```bash
ghostcart3r-numbertodetails --info +8801XXXXXXXXX
```

Help:
```bash
ghostcart3r-numbertodetails --help
```

Google dorks:
```bash
ghostcart3r-numbertodetails --dorks +8801XXXXXXXXX --type social_networks
```

Map:
```bash
ghostcart3r-numbertodetails --info +8801XXXXXXXXX --map
```

Note: Live location pawa jabe na. Number er prefix onujayi country/area/carrier info asbe.

## Credit

GhostCART3R-NumberToDetails is a modified edition based on PhoneIntel by the PhoneIntel Team, used under the GPL-3.0 License. Original license and notices are kept in `LICENSE`.
