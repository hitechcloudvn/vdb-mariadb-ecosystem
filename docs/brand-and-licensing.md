# Brand and licensing rules / Quy tắc nhãn hiệu và giấy phép

Every repository listed in this index follows these rules.

## Trademarks

1. MariaDB is a trademark of MariaDB plc / MariaDB Foundation. We use the name only to say what our
   software works with ("for MariaDB", "on MariaDB").
2. No MariaDB logo, seal or look-alike artwork in any repository, README, slide or badge.
3. Every README carries the disclaimer: *"Not an official product of, and not endorsed by, the MariaDB
   Foundation or MariaDB plc."* (Vietnamese: *"Không phải sản phẩm chính thức của, và không được
   MariaDB Foundation hay MariaDB plc bảo trợ."*)
4. Repository names start with `vdb-mariadb-` (HiTechCloud) or follow `mariadb-*-vi` (personal community
   projects), so they cannot be mistaken for official MariaDB repositories.
5. No claim of partnership, certification or sponsorship. The Ecosystem Hub status is described only as
   "listing in progress" ("đang trong quá trình tham gia") until it is confirmed in writing.

## Licences

1. HiTechCloud code: Apache-2.0. Workshop and documentation content: CC BY 4.0.
2. Personal projects: MIT (Rust crates MIT OR Apache-2.0).
3. We do not copy or vendor upstream code. MariaDB Server is GPLv2, MariaDB connectors are LGPL, and
   the MariaDB AI Plugins are GPL-2.0: we link to them and depend on them as separate programs.
4. The deprecated `MariaDB/mcp` server is not used; agent integrations target the official
   `mariadb/ai-plugins` and its `mariadb-shell` MCP server.

## Hygiene

1. No secrets, tokens, internal addresses or customer data. Each repository runs gitleaks and a policy
   check in CI.
2. No Dependabot, no auto-merge; changes after the first commit go through pull requests with green CI.
