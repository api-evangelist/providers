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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free MCP Data API offering access to IP rating data as described in the developer portal.
  name: IPRATE MCP Data API
  slug: iprate-mcp-data-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/iprate-eu/conformance/iprate-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iprate-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iprate-eu/llms/iprate-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iprate-eu-llms.txt
- group: other
  href: https://artifacts.apis.io/iprate-eu/hosts/iprate-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iprate-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/iprate-eu/vendors/iprate-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iprate-eu-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iprate.eu/terms/
- group: operate
  title: ''
  type: Support
  url: https://iprate.eu/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iprate.eu/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.iprate.eu/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://iprate.eu/developers/mcp/
- group: auth
  href: https://artifacts.apis.io/iprate-eu/security/iprate-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iprate-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iprate.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://iprate.eu/methodology/
- group: docs
  title: ''
  type: Documentation
  url: https://iprate.eu/methodology/
- group: start
  title: ''
  type: GettingStarted
  url: https://iprate.eu/analytics/
- group: company
  title: ''
  type: Blog
  url: https://iprate.eu/news/
coverage:
  checked: '2026-11-12'
  detail: Documentation provides a free MCP Data API but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://iprate.eu/developers/mcp/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: IPRATE provides data‑driven ratings of intellectual property firms across Europe. By ingesting official filing records from EUIPO, EPO and national offices, it ranks firms on six pillars such as filing volume, success rate, speed, rights survival and domestic work. The platform offers open data, analytics, methodology details and a free MCP Data API for developers.
image: https://iprate.eu/og-image.png
layout: provider
modified: '2026-11-12'
name: IPRATE
nav: Providers
network: true
overview: 'IPRATE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IP, Ratings, Europe, and Data.


  IPRATE''s developer surface includes support, documentation, getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 21.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iprate-eu/iprate-eu-2026-12-08T221232.png
security:
- kind: domain-security
  name: IPRATE Domain Security
  slug: iprate-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iprate-eu
tags:
- Company
- IP
- Ratings
- Europe
- Data
website: https://iprate.eu/
---
