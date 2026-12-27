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
  href: https://artifacts.apis.io/setpointio/security/setpointio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/setpointio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://setpoint.io
- group: company
  title: ''
  type: Blog
  url: https://setpoint.io/resources/
- group: operate
  title: ''
  type: ChangeLog
  url: https://new.setpoint.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://setpoint.io/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://setpoint.io/contact/
- group: other
  href: https://artifacts.apis.io/setpointio/privacy/setpointio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/setpointio-privacy-policy.yml
created: '2026-07-17'
description: Setpoint is a capital markets operating system for asset-backed finance. It embeds with borrowers and lenders to manage debt facilities — warehouse facilities, forward flow agreements, securitization, and fund/leverage finance — automating collateral verification, data standardization, and reporting across ABS and ABF markets. The platform (Capital OS and Data OS, plus PledgeCheck collateral certification and Setpoint Analytics) manages over $50 billion in financed assets annually. Setpoint is not currently a public API provider; this profile captures the company's identity and public web surface for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/setpointio.png
layout: provider
modified: '2026-07-21'
name: Setpoint.io
nav: Providers
network: true
overview: 'Setpoint.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Capital Markets, Asset-Backed Finance, and Debt Capital.


  Setpoint.io''s developer surface includes engineering blog, changelog, support, and 4 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/setpointio/setpointio-2026-09-02T155023.png
security:
- kind: domain-security
  name: Setpoint.io Domain Security
  slug: setpointio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: setpointio
tags:
- Company
- Fintech
- Capital Markets
- Asset-Backed Finance
- Debt Capital
- Securitization
- Warehouse Lending
- Financial Services
website: https://setpoint.io
---
