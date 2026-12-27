---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'Converts full old Vietnamese addresses (with district level, abbreviations such as P./Q./TP.HCM) to the new two-level commune + province format after the 2025 merger, returning a confidence label per '
  name: Address Conversion API
  slug: address-conversion-api
- description: Looks up which new commune or ward an old commune, ward or town (by commune, district and province) belongs to after the 2025 merger, citing the clause of the National Assembly Standing Committee reso
  name: Old Commune Lookup API
  slug: old-commune-lookup-api
- description: Returns Vietnamese public holidays for a year or a date, including compensatory days off and swapped working Saturdays, and counts or adds business days between dates. Data covers 2026-2040; free with
  name: Vietnam Public Holidays API
  slug: vietnam-public-holidays-api
- description: Generates VietQR bank-transfer QR codes (bank, account, amount, memo) as PNG/SVG images or as a VietQR string in JSON, with no key, as a replacement for img.vietqr.io and the retiring api.vietqr.io/v2
  name: VietQR API
  slug: vietqr-api
- description: Remote Model Context Protocol server (Streamable HTTP) for Claude, ChatGPT and Cursor exposing old-commune lookup, address conversion, address validation and province/commune listing tools. Usable wit
  name: Address MCP Server
  slug: address-mcp-server
- description: Remote Model Context Protocol server (Streamable HTTP) exposing Vietnamese public-holiday, date-check and business-day counting/adding tools. Listed in the official MCP Registry as io.dorabot/ngay-le.
  name: Holidays MCP Server
  slug: holidays-mcp-server
artifact_total: 13
common:
- group: start
  title: ''
  type: Sandbox
  url: https://dorabot.io/dora/phat-am/playground
- group: operate
  href: https://artifacts.apis.io/dorabot-io/rate-limits/dorabot-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dorabot-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dorabot-io/plans/dorabot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dorabot-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/dorabot-io/authentication/dorabot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dorabot-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/dorabot-io/llms/dorabot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dorabot-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/dorabot-io/mcp/dorabot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dorabot-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/dorabot-io/hosts/dorabot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dorabot-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/dorabot-io/vendors/dorabot-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dorabot-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://dorabot.io/dora/phat-am/trust
- group: company
  title: ''
  type: Newsroom
  url: https://dorabot.io/dora/phat-am/media
- group: auth
  href: https://artifacts.apis.io/dorabot-io/security/dorabot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dorabot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dorabot.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dorabot-io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dorabot.io/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: mailto:support@dorabot.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dorabot.io/dia-chi/nha-phat-trien/
- group: commercial
  title: ''
  type: Pricing
  url: https://dorabot.io/dia-chi/nha-phat-trien/
- group: company
  title: ''
  type: Facebook
  url: https://facebook.com/dorabot.io
created: '2026-12-24'
description: Dorabot (dorabot.io) is a Vietnamese company running Dora, an AI learning app that grades photographed homework and provides worked tests for grades 1-12, and Dora Tools, a suite of free browser tools (bulk barcode and QR generation, VietQR transfer codes, PDF/image to Word/Excel, tax and calendar tools). For developers it publishes free public APIs and remote MCP servers that convert old Vietnamese addresses to the two-level format in force after the 1 July 2025 province/commune merger, look up old communes against the official resolutions, return Vietnamese public holidays and business-day counts, and generate VietQR payment codes, plus open data (CC BY 4.0) and client libraries on GitHub. Not affiliated with the Shenzhen logistics-robotics company Dorabot (dorabot.com).
image: https://dorabot.io/wp-content/uploads/2024/04/dorabot-og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at dorabot.io; 9 tools listed.
  name: Dorabot MCP Server
  slug: dorabot-io-mcp-yml
- description: ''
  name: Dorabot MCP Server
  slug: servers
- description: ''
  name: Dorabot MCP Server
  slug: servers-2
modified: '2026-12-24'
name: Dorabot
nav: Providers
network: true
overview: 'Dorabot is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Old Commune Lookup API, and 5 more. Tagged areas include Company, Addresses, Geocoding, Vietnam, and Holidays.


  Dorabot''s developer surface includes sandbox, authentication, support, pricing, and 14 more developer resources.'
plans:
- name: Dorabot Plans Pricing
  plan_count: 4
  slug: dorabot-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: Dorabot Rate Limits
  slug: dorabot-io-rate-limits
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 19.5
      score: 13.7
      weight: 0.15
    base: 37.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.94
  coverage:
    artifact_dirs: 12
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 41.9
    discoverability: 81.7
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dorabot Authentication
  slug: dorabot-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dorabot Domain Security
  slug: dorabot-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dorabot-io
tags:
- Company
- Addresses
- Geocoding
- Vietnam
- Holidays
- Calendar
- QR Codes
- Payments
- Open Data
- MCP
- Education
website: https://dorabot.io/
---
