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
  href: https://artifacts.apis.io/niji/hosts/niji-hosts.yml
  title: ''
  type: Hosts
  url: hosts/niji-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.niji.fr/
- group: auth
  href: https://artifacts.apis.io/niji/security/niji-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/niji-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.niji.fr/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.niji.fr/fr/politique-de-vie-privee
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.niji.fr/fr/mentions-legales
- group: company
  title: ''
  type: Blog
  url: https://www.niji.fr/fr/we/actualites
coverage:
  checked: '2026-11-24'
  detail: Niji is a French consulting firm; www.niji.fr and ai.niji.fr describe services only, no llms.txt or OpenAPI is served, and support.niji.fr is a GLPI client-helpdesk login rather than a developer surface.
  evidence:
  - status: 404
    url: https://www.niji.fr/llms.txt
  - status: 404
    url: https://www.niji.fr/openapi.json
  - status: 404
    url: https://ai.niji.fr/openapi.json
  - status: 200
    url: https://ai.niji.fr/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Niji is an independent French digital transformation consultancy (founded about 25 years ago, 1,400+ staff) combining strategy consulting, design, technology, data and cybersecurity, with an AI-Driven practice (ai.niji.fr) offering AI strategy, AI factory, agentic automation and data & trust services. It is a services firm and publishes no public developer API.
layout: provider
modified: '2026-11-24'
name: Niji
nav: Providers
network: true
overview: 'Niji is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Digital Transformation, Artificial Intelligence, and Cybersecurity.


  Niji''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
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
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Niji Domain Security
  slug: niji-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: niji
tags:
- Company
- Consulting
- Digital Transformation
- Artificial Intelligence
- Cybersecurity
- Data
- France
website: https://www.niji.fr/
---
