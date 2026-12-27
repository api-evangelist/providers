---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: signal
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
  score: 2.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/andre-vote/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/andre-vote/hosts/andre-vote-hosts.yml
  title: ''
  type: Hosts
  url: hosts/andre-vote-hosts.yml
- group: other
  href: https://artifacts.apis.io/andre-vote/vendors/andre-vote-vendors.yml
  title: ''
  type: Vendors
  url: vendors/andre-vote-vendors.yml
- group: auth
  href: https://artifacts.apis.io/andre-vote/security/andre-vote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andre-vote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://andre.vote/
- group: operate
  title: ''
  type: Support
  url: https://andre.vote/a-propos
- group: start
  title: ''
  type: SignUp
  url: https://andre.vote/auth
- group: start
  title: ''
  type: Login
  url: https://andre.vote/auth
coverage:
  checked: '2026-11-01'
  detail: No public API documentation or machine‑readable contract is available on the provider's website.
  evidence:
  - status: 200
    url: https://andre.vote/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: André is an AI‑powered web application that analyses French election results dating back to 1999. It aggregates official voting data, maps, and demographic information to help users understand constituencies, communes, and individual polling stations. The service provides visualizations, vote reserve statistics, typologies, and temporal evolution insights, all accessible through an intuitive interface.
image: https://andre.vote/img/andre.png
layout: provider
modified: '2026-11-01'
name: André
nav: Providers
network: true
overview: 'André is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Elections, France, Artificial Intelligence, Data Analysis, and Civic Tech.


  André''s developer surface includes support, signup flow, and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 13.3
      score: 1.0
      weight: 0.15
    base: 9.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.28
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andre-vote/andre-vote-2026-12-08T192234.png
security:
- kind: authentication
  name: André Authentication
  slug: andre-vote-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: André Domain Security
  slug: andre-vote-domain-security
  summary_line: TLSv1.3 · DMARC
slug: andre-vote
tags:
- Elections
- France
- Artificial Intelligence
- Data Analysis
- Civic Tech
website: https://andre.vote/
---
