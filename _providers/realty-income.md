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
  href: https://artifacts.apis.io/realty-income/hosts/realty-income-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/realty-income-hosts.yml
- group: other
  href: https://artifacts.apis.io/realty-income/vendors/realty-income-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/realty-income-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.realtyincome.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.realtyincome.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/realty-income/security/realty-income-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realty-income-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/realty-income-corporation
- group: company
  title: ''
  type: Website
  url: https://www.realtyincome.com
coverage:
  checked: '2026-12-19'
  detail: No machine‑readable API specification was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.realtyincome.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-05'
description: Realty Income, a Fortune 1000 real estate investment trust, owns and operates commercial properties across the United States and internationally. The company provides a stable monthly dividend and focuses on long-term, net‑lease agreements with high‑quality tenants. Public API documentation is not yet catalogued in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/realty-income.png
layout: provider
modified: '2026-05-05'
name: Realty Income
nav: Providers
network: true
overview: Realty Income is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include real-estate, investment-trust, commercial-properties, dividend, and api-evangelist.
random_paper: 17
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 7.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 0.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/realty-income/realty-income-2026-06-20T192651.png
security:
- kind: domain-security
  name: Realty Income Domain Security
  slug: realty-income-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: realty-income
tags:
- real-estate
- investment-trust
- commercial-properties
- dividend
- api-evangelist
website: https://www.realtyincome.com
---
