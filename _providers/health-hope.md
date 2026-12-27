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
- group: other
  href: https://artifacts.apis.io/health-hope/hosts/health-hope-hosts.yml
  title: ''
  type: Hosts
  url: hosts/health-hope-hosts.yml
- group: other
  href: https://artifacts.apis.io/health-hope/vendors/health-hope-vendors.yml
  title: ''
  type: Vendors
  url: vendors/health-hope-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.healthhope.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healthhope.org/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.healthhope.org/blog
- group: auth
  href: https://artifacts.apis.io/health-hope/security/health-hope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/health-hope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healthhope.org
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: error
    url: https://api.healthhope.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Health Hope, operating as Healthy Hope, is a nonprofit organization dedicated to simplifying health insurance enrollment and making healthcare support accessible and affordable for all. Founded in 2020, the organization provides patient assistance program enrollment, prescription cost savings, and guidance through the ACA marketplace, helping over 50,000 individuals and families find affordable coverage. Their mission focuses on reducing medication costs and streamlining insurance processes through an online platform and personalized assistance.
layout: provider
modified: '2026-12-03'
name: Health Hope
nav: Providers
network: true
overview: 'Health Hope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Non-Profit, Insurance, Healthcare, and Patient Assistance.


  Health Hope''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/health-hope/health-hope-2026-12-08T214044.png
security:
- kind: domain-security
  name: Health Hope Domain Security
  slug: health-hope-domain-security
  summary_line: TLSv1.3 · HSTS
slug: health-hope
tags:
- Health
- Non-Profit
- Insurance
- Healthcare
- Patient Assistance
website: https://www.healthhope.org
---
