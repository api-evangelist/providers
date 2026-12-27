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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/primal-kitchen/llms/primal-kitchen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/primal-kitchen-llms.txt
- group: agent
  href: https://artifacts.apis.io/primal-kitchen/well-known/primal-kitchen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/primal-kitchen-well-known.yml
- group: other
  href: https://artifacts.apis.io/primal-kitchen/hosts/primal-kitchen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/primal-kitchen-hosts.yml
- group: other
  href: https://artifacts.apis.io/primal-kitchen/vendors/primal-kitchen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/primal-kitchen-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.primalkitchen.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.primalkitchen.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.primalkitchen.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/primal-kitchen/security/primal-kitchen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primal-kitchen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://primalkitchen.com
created: '2026-12-17'
description: Primal Kitchen creates a line of sauces, condiments, and pantry staples made with integrity, free from high fructose corn syrup, gluten, soy, and canola oils. The brand focuses on health-conscious, flavorful products that support a balanced lifestyle, offering options for various dietary preferences and emphasizing clean, natural ingredients.
image: http://www.primalkitchen.com/cdn/shop/files/Logo_Shop_App.png?v=1731532666
layout: provider
modified: '2026-12-17'
name: Primal Kitchen
nav: Providers
network: true
overview: Primal Kitchen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Health, Nutrition, Sauces, and Condiments.
random_paper: 32
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.6
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Primal Kitchen Domain Security
  slug: primal-kitchen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: primal-kitchen
tags:
- Food
- Health
- Nutrition
- Sauces
- Condiments
- Clean-Ingredients
website: https://primalkitchen.com
---
