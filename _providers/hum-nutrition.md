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
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 11.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hum-nutrition/llms/hum-nutrition-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hum-nutrition-llms.txt
- group: agent
  href: https://artifacts.apis.io/hum-nutrition/well-known/hum-nutrition-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hum-nutrition-well-known.yml
- group: other
  href: https://artifacts.apis.io/hum-nutrition/hosts/hum-nutrition-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hum-nutrition-hosts.yml
- group: other
  href: https://artifacts.apis.io/hum-nutrition/vendors/hum-nutrition-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hum-nutrition-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humnutrition.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.humnutrition.com
- group: start
  title: ''
  type: SignUp
  url: https://www.humnutrition.com/get_started/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.humnutrition.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.humnutrition.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.humnutrition.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.humnutrition.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HumNutrition
- group: auth
  href: https://artifacts.apis.io/hum-nutrition/security/hum-nutrition-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hum-nutrition-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.humnutrition.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://help.humnutrition.com/mcp
  - status: 401
    url: https://support.humnutrition.com/mcp
  - status: 200
    url: https://www.humnutrition.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: HUM Nutrition is a health and wellness company offering science‑backed vitamin and supplement subscriptions. Their platform lets customers personalize daily nutrition packs targeting skin, hair, mood, metabolism, gut health, and longevity, with a focus on sustainable packaging and clinically tested ingredients. The company provides an API for product catalogs, order management, and subscription services, supporting developers building health‑focused applications.
layout: provider
modified: '2026-12-03'
name: HUM Nutrition
nav: Providers
network: true
overview: 'HUM Nutrition is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Nutrition, Supplements, and Wellness.


  HUM Nutrition''s developer surface includes support, signup flow, engineering blog, documentation, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 12.1
      score: 14.0
      weight: 0.15
    base: 14.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.25
  coverage:
    artifact_dirs: 11
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hum-nutrition/hum-nutrition-2026-12-08T215402.png
security:
- kind: domain-security
  name: HUM Nutrition Domain Security
  slug: hum-nutrition-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hum-nutrition
tags:
- Health
- Nutrition
- Supplements
- Wellness
website: https://www.humnutrition.com/
---
