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
  href: https://artifacts.apis.io/patterncomputer/hosts/patterncomputer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patterncomputer-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.patterncomputer.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.patterncomputer.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.patterncomputer.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.patterncomputer.com/blog/
- group: auth
  href: https://artifacts.apis.io/patterncomputer/security/patterncomputer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patterncomputer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.patterncomputer.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.patterncomputer.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Patterncomputer, also known as Pattern Computer Inc., is a next‑generation AI/ML platform provider. It offers the Pattern Discovery Engine™ (PDE™), a proprietary end‑to‑end system that discovers novel patterns in complex data using advanced mathematics and Explainable AI (XAI). The company serves sectors such as personalized medicine, financial trading, and scientific research, delivering transparent insights that accelerate innovation and decision‑making.
image: https://www.patterncomputer.com/wp-content/uploads/PCI-New-Logo-White-313.png
layout: provider
modified: '2026-12-18'
name: Patterncomputer
nav: Providers
network: true
overview: 'Patterncomputer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Data Science, and Healthcare.


  Patterncomputer''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Patterncomputer Domain Security
  slug: patterncomputer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: patterncomputer
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Data Science
- Healthcare
- Finance
website: https://www.patterncomputer.com
---
