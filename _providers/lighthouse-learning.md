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
  href: https://artifacts.apis.io/lighthouse-learning/hosts/lighthouse-learning-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lighthouse-learning-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lighthouse-learning.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.lighthouse-learning.com/news/
- group: docs
  title: ''
  type: Documentation
  url: https://help.lighthouse-learning.com/
- group: auth
  href: https://artifacts.apis.io/lighthouse-learning/security/lighthouse-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lighthouse-learning-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lighthouse-learning.com
coverage:
  checked: '2026-12-14'
  detail: The domain lighthouselearning.com is parked and shows a sales page, with no API documentation.
  evidence:
  - status: 200
    url: https://lighthouselearning.com
  reason: not-a-software-company
  state: none
created: '2026-12-14'
description: Lighthouse Learning is an Indian education network that provides K‑12 schools, early childhood programs, and enrichment services across the country. It focuses on nurturing young minds with values, creativity, and curiosity, helping students thrive beyond classrooms and shaping a brighter future. The organization partners with schools and educators to deliver innovative curricula, digital learning tools, and holistic development initiatives.
image: https://www.lighthouse-learning.com/wp-content/uploads/2025/10/Lighthouse-Logo-Grey-1.png
layout: provider
modified: '2026-12-14'
name: Lighthouse Learning
nav: Providers
network: true
overview: 'Lighthouse Learning is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, K-12, Early Childhood, EdTech, and India.


  Lighthouse Learning''s developer surface includes documentation and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.99
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: derived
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
  name: Lighthouse Learning Domain Security
  slug: lighthouse-learning-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: lighthouse-learning
tags:
- Education
- K-12
- Early Childhood
- EdTech
- India
website: https://lighthouse-learning.com
---
