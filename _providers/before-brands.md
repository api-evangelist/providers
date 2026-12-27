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
- group: auth
  href: https://artifacts.apis.io/before-brands/security/before-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/before-brands-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beforebrands.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/before-brands-inc.
coverage:
  checked: '2026-08-06'
  detail: Before Brands was absorbed into Nestle Health Science — beforebrands.com now delegates to nestle.com nameservers, resolves to the sitedetour.com parking host and returns 404, while spoonfulone.com 301s to nestlehealthscience.com whose SpoonfulOne brand page itself 301s to a generic brand index, so there is no company surface left to profile.
  evidence:
  - status: 404
    url: http://beforebrands.com/
  - status: 301
    url: https://spoonfulone.com/
  - status: 301
    url: https://www.nestlehealthscience.com/brands/spoonfulone
  - status: 404
    url: http://beforebrands.com/openapi.json
  - status: 404
    url: http://beforebrands.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/beforebrands
  reason: defunct
  state: none
created: '2026-08-06'
description: 'Before Brands, Inc. was a Menlo Park, California science-based food and nutrition company founded on Stanford allergy research by Dr. Kari Nadeau, best known for SpoonfulOne — a consumer early-allergen-introduction product line that blended sixteen commonly allergenic proteins into daily servings for infants and toddlers. Nestle Health Science took a minority stake plus ex-US licensing rights in 2019 and later absorbed the business outright. It was a consumer packaged goods company, not a software company: it never operated a developer program, published no API, SDK or webhook surface, and its own domain is now controlled by Nestle and no longer serves a site.'
layout: provider
modified: '2026-08-06'
name: Before Brands
nav: Providers
network: true
overview: Before Brands is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Packaged Goods, Nutrition, and Health.
random_paper: 26
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 2
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Before Brands Domain Security
  slug: before-brands-domain-security
  summary_line: DMARC
slug: before-brands
tags:
- Company
- Food and Beverage
- Consumer Packaged Goods
- Nutrition
- Health
- Allergy
- Infant Nutrition
- Acquired
website: https://beforebrands.com
---
