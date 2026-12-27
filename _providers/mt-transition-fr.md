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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mt-transition-fr/llms/mt-transition-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mt-transition-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/mt-transition-fr/well-known/mt-transition-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mt-transition-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/mt-transition-fr/hosts/mt-transition-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mt-transition-fr-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mt-transition.fr/es/aviso-legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mt-transition.fr/confidentialite/
- group: auth
  href: https://artifacts.apis.io/mt-transition-fr/security/mt-transition-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mt-transition-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mt-transition.fr/
coverage:
  checked: '2026-11-18'
  detail: The site provides no machine‑readable API specifications or developer documentation.
  evidence:
  - status: 200
    url: https://mt-transition.fr/
  reason: not-a-software-company
  state: none
created: '2026-11-18'
description: MT-Transition is a French cabinet specializing in industrial management transition. It provides rapid deployment of experienced interim managers for site directors, production, supply chain, quality, and IT roles. Clients receive three qualified profiles within 72 hours, with a guaranteed callback within two hours. Services cover a wide range of sectors including automotive, aerospace, agro‑food, and construction, offering tailored solutions for operational challenges, turnaround projects, and digital transformations.
image: https://mt-transition.fr/wp-content/uploads/2026/07/mt-transition-soudeur-atelier.jpg
layout: provider
modified: '2026-11-18'
name: MT-Transition
nav: Providers
network: true
overview: MT-Transition is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Management, Transition, Industrial, and Consulting.
random_paper: 30
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.45
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MT-Transition Domain Security
  slug: mt-transition-fr-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: mt-transition-fr
tags:
- Company
- Management
- Transition
- Industrial
- Consulting
website: https://mt-transition.fr/
---
