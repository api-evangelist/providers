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
  href: https://artifacts.apis.io/remepy/hosts/remepy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/remepy-hosts.yml
- group: other
  href: https://artifacts.apis.io/remepy/vendors/remepy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/remepy-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.remepy.com/news
- group: start
  title: ''
  type: Login
  url: https://www.remepy.com/log-in
- group: company
  title: ''
  type: Blog
  url: https://www.remepy.com/blog
- group: auth
  href: https://artifacts.apis.io/remepy/security/remepy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remepy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.remepy.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.remepy.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Remepy is a pioneering biotech company developing Hybrid Drugs, a new class of medicine that integrates pharmaceutical molecules with AI-driven digital therapeutic protocols. By combining software and drug science, Remepy aims to improve outcomes for Parkinson’s disease, oncology, women’s health and other conditions. The platform delivers app-based interventions that enhance motor, cognitive and mental function, and is regulated under FDA drug‑SaMD pathways. Remepy’s mission is to create precision medicines that adapt to patients' needs through continuous data and software updates.
image: https://cdn.prod.website-files.com/640896ce6d94fe8ab42f7fca/663777d745eeb438b0a7dcf5_img.png
layout: provider
modified: '2026-12-20'
name: Remepy
nav: Providers
network: true
overview: 'Remepy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Hybrid-Drugs, Artificial Intelligence, and Healthcare.


  Remepy''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 7.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remepy Domain Security
  slug: remepy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: remepy
tags:
- Company
- Biotechnology
- Hybrid-Drugs
- Artificial Intelligence
- Healthcare
website: https://www.remepy.com/
---
