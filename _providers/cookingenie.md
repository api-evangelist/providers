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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/cookingenie/plans/cookingenie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cookingenie-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cookingenie/llms/cookingenie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cookingenie-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cookingenie.com/content/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.cookingenie.com/
- group: company
  title: ''
  type: Blog
  url: https://cookingenie.com/content/blog/
- group: other
  href: https://artifacts.apis.io/cookingenie/hosts/cookingenie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cookingenie-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cookingenie/security/cookingenie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cookingenie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cookingenie.com
- group: docs
  title: ''
  type: Documentation
  url: https://cookingenie.com/about-us
coverage:
  checked: '2026-10-11'
  detail: Tried common OpenAPI endpoints on cookingenie.com and subdomains, all returned 404, no machine‑readable spec found.
  evidence:
  - status: 404
    url: https://cookingenie.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: CookinGenie connects users with professional private chefs who deliver personalized, in‑home dining experiences across more than 75 cities. The platform lets customers browse vetted chefs, view menus, and book meals for events ranging from intimate dinners to large gatherings. It offers a mobile app for seamless ordering, integrates with payment and gift‑card options, and provides safety and background‑check assurances. While the service focuses on curated chef experiences, it also supplies meal‑prep and catering solutions, positioning itself as a marketplace for on‑demand culinary talent.
layout: provider
modified: '2026-10-10'
name: CookinGenie
nav: Providers
network: true
overview: 'CookinGenie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cooking, Artificial Intelligence, Meal Planning, and Grocery.


  CookinGenie''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
plans:
- name: CookinGenie Plans Pricing
  plan_count: 3
  slug: cookingenie-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cookingenie/cookingenie-2026-11-03T125247.png
security:
- kind: domain-security
  name: CookinGenie Domain Security
  slug: cookingenie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cookingenie
tags:
- Company
- Cooking
- Artificial Intelligence
- Meal Planning
- Grocery
website: https://www.cookingenie.com
---
