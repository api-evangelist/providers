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
- group: agent
  href: https://artifacts.apis.io/matchmaker-frankfurt-de/llms/matchmaker-frankfurt-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matchmaker-frankfurt-de-llms.txt
- group: other
  href: https://artifacts.apis.io/matchmaker-frankfurt-de/hosts/matchmaker-frankfurt-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matchmaker-frankfurt-de-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://matchmaker-frankfurt.de/vertragsadmin/login/
- group: auth
  href: https://artifacts.apis.io/matchmaker-frankfurt-de/security/matchmaker-frankfurt-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matchmaker-frankfurt-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matchmaker-frankfurt.de/
- group: operate
  title: ''
  type: Contact
  url: https://matchmaker-frankfurt.de/kontakt/
- group: other
  title: ''
  type: Imprint
  url: https://matchmaker-frankfurt.de/impressum/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matchmaker-frankfurt.de/datenschutz/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://matchmaker-frankfurt.de/
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: Matchmaker Frankfurt is a professional photography service based in Frankfurt, Germany, specializing in creating high‑quality dating profile pictures for platforms such as Tinder, Bumble, and Hinge. The company offers outdoor photo‑walks, personalized styling advice, and full image selection and editing, helping clients improve their online dating success through better visual presentation.
image: https://matchmaker-frankfurt.de/assets/images/portrait-after.png
layout: provider
modified: '2026-11-18'
name: Matchmaker Frankfurt
nav: Providers
network: true
overview: Matchmaker Frankfurt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Photography, Dating, Frankfurt, Germany, and Services.
random_paper: 3
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/matchmaker-frankfurt-de/matchmaker-frankfurt-de-2026-12-08T230317.png
security:
- kind: domain-security
  name: Matchmaker Frankfurt Domain Security
  slug: matchmaker-frankfurt-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matchmaker-frankfurt-de
tags:
- Photography
- Dating
- Frankfurt
- Germany
- Services
website: https://matchmaker-frankfurt.de/
---
