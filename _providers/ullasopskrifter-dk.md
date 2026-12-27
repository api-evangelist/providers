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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ullasopskrifter-dk/well-known/ullasopskrifter-dk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ullasopskrifter-dk-well-known.yml
- group: other
  href: https://artifacts.apis.io/ullasopskrifter-dk/hosts/ullasopskrifter-dk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ullasopskrifter-dk-hosts.yml
- group: other
  href: https://artifacts.apis.io/ullasopskrifter-dk/vendors/ullasopskrifter-dk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ullasopskrifter-dk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ullasopskrifter-dk/security/ullasopskrifter-dk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ullasopskrifter-dk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ullasopskrifter.dk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ullasopskrifter.dk/privatliv
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ullasopskrifter.dk/vilkaar
coverage:
  checked: '2026-11-27'
  detail: Ullas Opskrifter is a recipe website without a public API offering.
  evidence:
  - status: 200
    url: https://ullasopskrifter.dk/
  reason: not-a-software-company
  state: none
created: '2026-11-27'
description: Ullas Opskrifter provides a collection of recipes used in home economics education at Lyngby Private School, along with contributions from other kitchens. The site offers categorized recipes for baking, cooking, desserts, and more, supporting users to search and explore Danish culinary traditions.
layout: provider
modified: '2026-11-27'
name: Ullas Opskrifter
nav: Providers
network: true
overview: Ullas Opskrifter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recipes, Cooking, Education, and Denmark.
random_paper: 14
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ullas Opskrifter Domain Security
  slug: ullasopskrifter-dk-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ullasopskrifter-dk
tags:
- Company
- Recipes
- Cooking
- Education
- Denmark
website: https://ullasopskrifter.dk/
---
