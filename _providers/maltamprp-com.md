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
api_count: 1
apis:
- description: API documentation for the Malta MPRP Guide, providing information on residency programmes.
  name: Malta MPRP Guide API
  slug: malta-mprp-guide-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/maltamprp-com/llms/maltamprp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maltamprp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/maltamprp-com/hosts/maltamprp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maltamprp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/maltamprp-com/vendors/maltamprp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maltamprp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maltamprp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maltamprp.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.maltamprp.com/malta-mprp/guides
- group: auth
  href: https://artifacts.apis.io/maltamprp-com/security/maltamprp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maltamprp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maltamprp.com/
coverage:
  checked: '2026-11-17'
  detail: Documentation pages are HTML only with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.maltamprp.com/malta-mprp/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: 'Independent, source‑referenced guide to the Malta Permanent Residence Programme (MPRP): eligibility, contribution amounts, property or rent requirements, fees, process and family rules. Provides a cost calculator and detailed information for investors seeking Maltese residency by investment.'
image: https://www.maltamprp.com/og?title=Malta%20MPRP%20Guide%202026%3A%20Malta%20Permanent%20Residence%20Programme
layout: provider
modified: '2026-11-17'
name: Malta MPRP Guide
nav: Providers
network: true
overview: 'Malta MPRP Guide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Residency, Investment, Malta, guide, and Permanent-Residence.


  Malta MPRP Guide''s developer surface includes documentation and 7 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malta
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maltamprp-com/maltamprp-com-2026-12-08T225856.png
security:
- kind: domain-security
  name: Malta MPRP Guide Domain Security
  slug: maltamprp-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: maltamprp-com
tags:
- Residency
- Investment
- Malta
- guide
- Permanent-Residence
website: https://maltamprp.com/
---
