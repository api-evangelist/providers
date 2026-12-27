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
  href: https://artifacts.apis.io/iadinternational-com/hosts/iadinternational-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iadinternational-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iadinternational-com/vendors/iadinternational-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iadinternational-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iadgroup.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.iadgroup.com/en/press/
- group: auth
  href: https://artifacts.apis.io/iadinternational-com/security/iadinternational-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iadinternational-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iadinternational.com/en/
- group: other
  href: https://artifacts.apis.io/iadinternational-com/privacy/iadinternational-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iadinternational-com-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://iadinternational.com/en/
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: IAD Group is an international real estate, digital and network marketing firm offering integrated services across property development, investment, and technology-driven marketing solutions. The company focuses on delivering innovative real estate projects, digital transformation services, and network marketing strategies to clients worldwide, leveraging a global presence and expertise in multiple sectors.
layout: provider
modified: '2026-10-22'
name: IAD
nav: Providers
network: true
overview: IAD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Digital Marketing, Network Marketing, and Technology.
random_paper: 26
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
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
screenshot: https://apis.io/screenshots/iadinternational-com/iadinternational-com-2026-11-03T133600.png
security:
- kind: domain-security
  name: IAD Domain Security
  slug: iadinternational-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iadinternational-com
tags:
- Company
- Real Estate
- Digital Marketing
- Network Marketing
- Technology
website: https://iadinternational.com/en/
---
