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
  href: https://artifacts.apis.io/conapto/hosts/conapto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conapto-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.conapto.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.conapto.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.conapto.com/news/
- group: auth
  href: https://artifacts.apis.io/conapto/security/conapto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conapto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.conapto.com/
- group: other
  href: https://artifacts.apis.io/conapto/privacy/conapto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conapto-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.conapto.com/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: Conapto provides scalable, secure and sustainable data center colocation and cloud connectivity services. Based in Sweden, Conapto offers flexible colocation solutions, interconnect, cloud‑connect, and sale‑leaseback options for enterprises seeking reliable infrastructure with low carbon footprint. The company emphasizes climate‑responsible operations, high availability, and competitive electricity costs, serving customers across Europe and globally.
image: https://www.conapto.com/wp-content/uploads/2018/09/slide_front_1.jpg
layout: provider
modified: '2026-10-15'
name: Conapto
nav: Providers
network: true
overview: 'Conapto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Colocation, Cloud Connectivity, and Sustainability.


  Conapto''s developer surface includes support and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.96
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conapto/conapto-2026-11-03T125041.png
security:
- kind: domain-security
  name: Conapto Domain Security
  slug: conapto-domain-security
  summary_line: TLSv1.3 · HSTS
slug: conapto
tags:
- Company
- Data Center
- Colocation
- Cloud Connectivity
- Sustainability
website: https://www.conapto.com/
---
