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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/navitas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/navitas/hosts/navitas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/navitas-hosts.yml
- group: other
  href: https://artifacts.apis.io/navitas/vendors/navitas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/navitas-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.navitas.com/about/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.navitas.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.navitas.com/about/leadership/
- group: auth
  href: https://artifacts.apis.io/navitas/security/navitas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navitas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://navitas.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://navitas.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Navitas is a world‑leading international education group offering premium study experiences across more than 100 colleges and campuses in 18 countries. Founded in 1994 in Perth, Australia, Navitas provides life‑changing learning opportunities, student wellbeing support, and innovative university partnership models, aiming to transform lives through education and foster economic, environmental and social impact.
layout: provider
modified: '2026-12-14'
name: Navitas
nav: Providers
network: true
overview: Navitas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, International, University, Student Support, and Company.
random_paper: 38
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 7.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Navitas Domain Security
  slug: navitas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: navitas
tags:
- Education
- International
- University
- Student Support
- Company
website: https://navitas.com
---
