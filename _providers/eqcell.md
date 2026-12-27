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
    agentic_commerce: platform
    auth_clarity: false
    cli: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/eqcell/llms/eqcell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eqcell-llms.txt
- group: agent
  href: https://artifacts.apis.io/eqcell/well-known/eqcell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eqcell-well-known.yml
- group: other
  href: https://artifacts.apis.io/eqcell/hosts/eqcell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eqcell-hosts.yml
- group: other
  href: https://artifacts.apis.io/eqcell/vendors/eqcell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eqcell-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.eqcell.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.eqcell.com/blog
- group: auth
  href: https://artifacts.apis.io/eqcell/security/eqcell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eqcell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eqcell.com/
coverage:
  checked: '2026-12-01'
  detail: The provider's website does not expose any API documentation or machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.eqcell.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: eQcell Inc. is a Canada‑based clinical‑stage regenerative medicine company focused on developing mesenchymal stromal cell (MSC) therapies for veterinary applications. Founded on over a decade of research at the University of Guelph’s Ontario Veterinary College, the company offers culture‑expanded adult and neonatal MSC products for horses and dogs, conducts clinical trials in North America, and pursues a One Health approach to translate animal data to human health. eQcell provides MSC isolation services, autologous cell banking, and collaborates with academic partners to advance regenerative therapies for a range of conditions in sporting and domestic animals.
image: https://static.wixstatic.com/media/5814b5_887b073ee73a42df9740327f479c458a~mv2.png/v1/fill/w_650,h_233,al_c/5814b5_887b073ee73a42df9740327f479c458a~mv2.png
layout: provider
modified: '2026-12-01'
name: eQcell Inc.
nav: Providers
network: true
overview: 'eQcell Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Regenerative Medicine, Veterinary, Stem Cells, and Clinical Trials.


  eQcell Inc.''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.63
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eQcell Inc. Domain Security
  slug: eqcell-domain-security
  summary_line: TLSv1.3 · HSTS
slug: eqcell
tags:
- Company
- Regenerative Medicine
- Veterinary
- Stem Cells
- Clinical Trials
website: https://www.eqcell.com/
---
