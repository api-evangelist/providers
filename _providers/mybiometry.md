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
  href: https://artifacts.apis.io/mybiometry/hosts/mybiometry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mybiometry-hosts.yml
- group: other
  href: https://artifacts.apis.io/mybiometry/vendors/mybiometry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mybiometry-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.mybiometry.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.mybiometry.com/team
- group: auth
  href: https://artifacts.apis.io/mybiometry/security/mybiometry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mybiometry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mybiometry.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.mybiometry.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: myBiometry provides a patented sensor and data‑science platform that measures airway inflammation via fractional exhaled nitric oxide (FeNO) to predict and prevent asthma attacks. Their app aggregates clinical and environmental risk factors, delivers personalized risk models, actionable insights, and guideline‑based coaching, aiming to improve self‑management for asthma patients at scale.
image: http://static1.squarespace.com/static/59959b6a15d5db786f1026a9/t/5ed6468ebe2ff463238f1b9a/1591101073474/myBiometry_logo_902x191.png?format=1500w
layout: provider
modified: '2026-12-16'
name: myBiometry
nav: Providers
network: true
overview: myBiometry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biometrics, Asthma, and Data Science.
random_paper: 25
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 12.1
      score: 3.3
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: myBiometry Domain Security
  slug: mybiometry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mybiometry
tags:
- Company
- Healthcare
- Biometrics
- Asthma
- Data Science
website: https://www.mybiometry.com/
---
