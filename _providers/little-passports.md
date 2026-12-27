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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/little-passports/llms/little-passports-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/little-passports-llms.txt
- group: other
  href: https://artifacts.apis.io/little-passports/hosts/little-passports-hosts.yml
  title: ''
  type: Hosts
  url: hosts/little-passports-hosts.yml
- group: other
  href: https://artifacts.apis.io/little-passports/vendors/little-passports-vendors.yml
  title: ''
  type: Vendors
  url: vendors/little-passports-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.littlepassports.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.littlepassports.com/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LittlePassports
- group: auth
  href: https://artifacts.apis.io/little-passports/security/little-passports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/little-passports-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.littlepassports.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.littlepassports.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.littlepassports.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.littlepassports.com/
coverage:
  checked: '2026-12-06'
  detail: Little Passports offers subscription boxes and has no public developer API.
  evidence:
  - status: 200
    url: https://www.littlepassports.com/
  reason: not-a-software-company
  state: none
created: '2026-12-05'
description: Little Passports offers monthly learning subscription boxes for children, delivering hands‑on projects, activity booklets, stories, stickers and more to spark curiosity about geography, science, animals and culture. Founded in 2009, the company creates themed adventures such as World Adventures, Science Expeditions and Kitchen Adventures, aiming to make education fun and immersive for kids aged 3‑12. Their platform includes an online shop, blog, educator resources and a support center, reflecting a commitment to early childhood development and family learning experiences.
image: https://www.littlepassports.com/assets/logo.png
layout: provider
modified: '2026-12-05'
name: Little Passports
nav: Providers
network: true
overview: 'Little Passports is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Kids, Subscription, Learning, and Geography.


  Little Passports'' developer surface includes pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: Little Passports Plans Pricing
  plan_count: 0
  slug: little-passports-plans-pricing
random_paper: 26
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 11.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.26
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/little-passports/little-passports-2026-12-08T224941.png
security:
- kind: domain-security
  name: Little Passports Domain Security
  slug: little-passports-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: little-passports
tags:
- Education
- Kids
- Subscription
- Learning
- Geography
website: https://www.littlepassports.com/
---
