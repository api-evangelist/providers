---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/nutrition-coordinating-center/plans/nutrition-coordinating-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nutrition-coordinating-center-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nutrition-coordinating-center/changelog/nutrition-coordinating-center-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nutrition-coordinating-center-changelog.yml
- group: other
  href: https://artifacts.apis.io/nutrition-coordinating-center/hosts/nutrition-coordinating-center-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nutrition-coordinating-center-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nutrition-coordinating-center/security/nutrition-coordinating-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutrition-coordinating-center-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ncc.umn.edu/
- group: operate
  title: ''
  type: Support
  url: https://www.ncc.umn.edu/ndsr-support/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ncc.umn.edu/products/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ncc.umn.edu/category/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.umn.edu
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/university-of-minnesota-nutrition-coordinating-center
coverage:
  checked: '2026-10-30'
  detail: NCC ships NDSR as licensed Windows desktop software and its database licensing page says the Excel data files are provided "without an application programming interface (API)", and no contract, llms.txt or developer docs exist on www.ncc.umn.edu.
  evidence:
  - status: 200
    url: https://www.ncc.umn.edu/data-format-content/
  - status: 200
    url: https://www.ncc.umn.edu/installation/
  - status: 404
    url: https://www.ncc.umn.edu/llms.txt
  reason: no-developer-program
  state: none
created: '2026-10-30'
description: The Nutrition Coordinating Center (NCC) at the University of Minnesota distributes and supports Nutrition Data System for Research (NDSR), desktop dietary analysis software for 24-hour recalls, food records, menus and recipes, and maintains the licensed NCC Food and Nutrient Database. The database is delivered as Excel files and NCC states it is provided without an API.
image: http://www.ncc.umn.edu/wp-content/uploads/2015/09/NCC-Logo.jpg
layout: provider
modified: '2026-10-30'
name: Nutrition Coordinating Center (University of Minnesota)
nav: Providers
network: true
overview: 'Nutrition Coordinating Center (University of Minnesota) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nutrition, Dietary Assessment, Food Composition, and Research.


  Nutrition Coordinating Center (University of Minnesota)''s developer surface includes changelog, support, pricing, and 7 more developer resources.'
plans:
- name: Nutrition Coordinating Center (University of Minnesota) Plans Pricing
  plan_count: 6
  slug: nutrition-coordinating-center-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 16.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nutrition Coordinating Center (University of Minnesota) Domain Security
  slug: nutrition-coordinating-center-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nutrition-coordinating-center
tags:
- Company
- Nutrition
- Dietary Assessment
- Food Composition
- Research
- University
website: https://www.ncc.umn.edu/
---
