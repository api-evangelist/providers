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
  href: https://artifacts.apis.io/lcsc/llms/lcsc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lcsc-llms.txt
- group: other
  href: https://artifacts.apis.io/lcsc/hosts/lcsc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lcsc-hosts.yml
- group: other
  href: https://artifacts.apis.io/lcsc/vendors/lcsc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lcsc-vendors.yml
- group: build
  href: https://artifacts.apis.io/lcsc/packages/lcsc-packages.yml
  title: ''
  type: SDKs
  url: packages/lcsc-packages.yml
- group: build
  href: https://artifacts.apis.io/lcsc/packages/lcsc-packages.yml
  title: ''
  type: Packages
  url: packages/lcsc-packages.yml
- group: auth
  href: https://artifacts.apis.io/lcsc/security/lcsc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lcsc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lcsc.com/
coverage:
  checked: '2026-10-27'
  detail: The API documentation page loads via JavaScript and provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.lcsc.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: LCSC Electronics is a Chinese online electronics components distributor offering a vast catalog of parts, fast shipping, and services such as BOM upload and API access for developers to integrate component search and ordering into their applications. The platform provides real-time inventory, pricing, and supports bulk purchases for engineers and manufacturers worldwide.
image: https://static.lcsc.com/feassets/pc/images/logo/logo.png
layout: provider
modified: '2026-10-27'
name: LCSC Electronics
nav: Providers
network: true
overview: LCSC Electronics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electronics, Distributor, and Components.
random_paper: 21
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lcsc/lcsc-2026-11-03T134736.png
security:
- kind: domain-security
  name: LCSC Electronics Domain Security
  slug: lcsc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lcsc
tags:
- Company
- Electronics
- Distributor
- Components
website: https://www.lcsc.com/
---
