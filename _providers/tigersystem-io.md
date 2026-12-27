---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tigersystem-io/llms/tigersystem-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tigersystem-io-llms.txt
- group: other
  href: https://artifacts.apis.io/tigersystem-io/hosts/tigersystem-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tigersystem-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tigersystem-io/vendors/tigersystem-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tigersystem-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/tigersystem-io/packages/tigersystem-io-packages.yml
  title: ''
  type: SDKs
  url: packages/tigersystem-io-packages.yml
- group: build
  href: https://artifacts.apis.io/tigersystem-io/packages/tigersystem-io-packages.yml
  title: ''
  type: Packages
  url: packages/tigersystem-io-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/paxx12/SnapmakerU1/releases
- group: auth
  href: https://artifacts.apis.io/tigersystem-io/security/tigersystem-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tigersystem-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tigersystem.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tigersystem.io/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.tigersystem.io/guides/connect-an-ai-assistant/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TigerTag-Project
- group: company
  title: ''
  type: Newsroom
  url: https://tigersystem.io/en/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tigersystem.io/en/privacy/tiger-nfc-connect
- group: start
  title: ''
  type: Sandbox
  url: https://tigersystem.io/en/playground
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tigersystem.io/en/terms/tiger-nfc-connect
coverage:
  checked: '2026-11-26'
  detail: The developer portal page references a Swagger API reference but provides no machine‑readable OpenAPI/Swagger document.
  evidence:
  - status: 200
    url: https://tigersystem.io/en/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: TigerSystem provides a suite of IoT‑enabled tools for 3D‑printing enthusiasts and professionals. Their platform lets users tap spools with NFC‑enabled phones to track filament usage, manage inventory, and integrate AI assistants for smart recommendations. The ecosystem includes desktop and web apps, hardware accessories, and SDKs for JavaScript and Python, supporting a community of makers and manufacturers.
image: https://tigersystem.io/en/opengraph-image?5122bf74a228b797
layout: provider
modified: '2026-11-26'
name: TigerSystem
nav: Providers
network: true
overview: 'TigerSystem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Printing, NFC Tags, Hardware Devices, and Open Standard.


  TigerSystem''s developer surface includes changelog, documentation, sandbox, and 12 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 17.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TigerSystem Domain Security
  slug: tigersystem-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tigersystem-io
tags:
- 3D Printing
- NFC Tags
- Hardware Devices
- Open Standard
website: https://tigersystem.io/
---
