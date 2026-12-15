#!/data/data/com.termux/files/usr/bin/bash
set -e
echo "[+] GhostCART3R-NumberToDetails installer"
echo "[+] Developer : GHOST CART3R"
pkg update -y
pkg install -y git python
if [ -d "$HOME/GhostCART3R-NumberToDetails/.git" ]; then
  cd "$HOME/GhostCART3R-NumberToDetails"
  git pull
else
  git clone https://github.com/GhostCART3R/GhostCART3R-NumberToDetails.git "$HOME/GhostCART3R-NumberToDetails"
  cd "$HOME/GhostCART3R-NumberToDetails"
fi
pip install .
echo "[+] Install complete"
echo "[+] Run: ghostcart3r-numbertodetails --info +8801XXXXXXXXX"
