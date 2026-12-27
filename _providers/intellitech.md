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
- group: auth
  href: https://artifacts.apis.io/intellitech/security/intellitech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intellitech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intellitech.com/
- group: other
  title: ''
  type: Products
  url: https://www.intellitech.com/products/boundary_scan_test.asp
- group: company
  title: ''
  type: Blog
  url: https://www.intellitech.com/company/news.asp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intellitech.com/legal/privacy_policy.asp
- group: start
  title: ''
  type: Login
  url: https://www.intellitech.com/secure/login.asp
- group: start
  title: ''
  type: SignUp
  url: https://www.intellitech.com/security/register.asp
- group: other
  href: https://artifacts.apis.io/intellitech/privacy/intellitech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intellitech-privacy-policy.yml
created: '2026-07-17'
description: Intellitech Corporation is a semiconductor test and design-for-test company based in Rochester, New Hampshire, specializing in IEEE 1149.1 (JTAG) boundary-scan technology. Its products include the Eclipse boundary-scan test development environment, the Scan Executive production test platform, and concurrent JTAG hardware testers such as the PT100 and JAF Pro, used for printed circuit board (PCB) testing, in-system FLASH programming, and FPGA configuration. Intellitech is an early Battery Ventures ("Battery Ventures I") portfolio company in the semiconductor sector. The company publishes product, legal, and customer-account pages on its website but does not expose a public developer API, OpenAPI definition, SDKs, or MCP surface.
image: https://www.intellitech.com/img/intellitech-logo.gif
layout: provider
modified: '2026-07-19'
name: Intellitech
nav: Providers
network: true
overview: 'Intellitech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductor Test, JTAG, Boundary Scan, and IEEE 1149.1.


  Intellitech''s developer surface includes engineering blog, signup flow, and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intellitech/intellitech-2026-07-25T222655.png
security:
- kind: domain-security
  name: Intellitech Domain Security
  slug: intellitech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: intellitech
tags:
- Company
- Semiconductor Test
- JTAG
- Boundary Scan
- IEEE 1149.1
- Design for Test
- FPGA
- PCB Testing
- Embedded Systems
- Hardware
website: https://www.intellitech.com/
---
