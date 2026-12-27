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
  href: https://artifacts.apis.io/orbis-medicines/hosts/orbis-medicines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbis-medicines-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbis-medicines/vendors/orbis-medicines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbis-medicines-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orbis-medicines/security/orbis-medicines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbis-medicines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orbismedicines.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.orbismedicines.com/
- group: company
  title: ''
  type: Blog
  url: https://www.orbismedicines.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.orbismedicines.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orbismedicines.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/orbis-medicines/privacy/orbis-medicines-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orbis-medicines-privacy-policy.yml
created: '2026-10-22'
description: Orbis Medicines is a biotech company focused on developing oral biologics using AI-driven chemical innovation. Their platform n Gen discovers n Cycle oral macrocycles, aiming to create oral medicines with biologic-like efficacy, addressing unmet therapeutic needs.
image: http://static1.squarespace.com/static/61dd406e56bdf97634a9b91a/t/61dd9e768e7e23670b35b0c3/1641913974339/logo-transp.png?format=1500w
layout: provider
modified: '2026-10-22'
name: Orbis Medicines
nav: Providers
network: true
overview: 'Orbis Medicines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Artificial Intelligence, Drug Discovery, and Oral Therapeutics.


  Orbis Medicines'' developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 9.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.26
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orbis-medicines/orbis-medicines-2026-11-03T140720.png
security:
- kind: domain-security
  name: Orbis Medicines Domain Security
  slug: orbis-medicines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orbis-medicines
tags:
- Company
- Biotechnology
- Artificial Intelligence
- Drug Discovery
- Oral Therapeutics
website: https://www.orbismedicines.com/
---
