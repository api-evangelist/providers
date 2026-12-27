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
  href: https://artifacts.apis.io/80percentsilver-com/hosts/80percentsilver-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/80percentsilver-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/80percentsilver-com/vendors/80percentsilver-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/80percentsilver-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/80percentsilver-com/security/80percentsilver-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/80percentsilver-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://80percentsilver.com/
- group: docs
  title: ''
  type: APIReference
  url: https://80percentsilver.com/api/spot
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://80percentsilver.com/privacy
- group: other
  href: https://artifacts.apis.io/80percentsilver-com/privacy/80percentsilver-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/80percentsilver-com-privacy-policy.yml
coverage:
  checked: '2026-10-31'
  detail: No API documentation or machine-readable contract was found; the listed API reference URL returns 404.
  evidence:
  - status: 404
    url: https://80percentsilver.com/api
  reason: not-a-software-company
  state: none
created: '2026-10-31'
description: 80 Percent Silver provides an online calculator for determining the melt value of silver and gold based on live spot prices. The site offers tools to calculate values for junk silver coins, bulk silver lots, and precious metal weights in various units, supporting both USD and CAD conversions. It also integrates data from external sources such as gold-api.com and frankfurter.dev for up-to-date pricing, and includes a privacy policy and affiliate links. The service aims to help collectors and investors quickly assess the monetary worth of their metal holdings.
image: https://80percentsilver.com/og-image.png
layout: provider
modified: '2026-10-31'
name: 80 Percent Silver
nav: Providers
network: true
overview: '80 Percent Silver is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Metals, Calculator, Investment, and Precious Metals.


  80 Percent Silver''s developer surface includes API reference and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/80percentsilver-com/80percentsilver-com-2026-12-08T090721.png
security:
- kind: domain-security
  name: 80 Percent Silver Domain Security
  slug: 80percentsilver-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: 80percentsilver-com
tags:
- Finance
- Metals
- Calculator
- Investment
- Precious Metals
website: https://80percentsilver.com/
---
