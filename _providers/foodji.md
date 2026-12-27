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
api_count: 1
apis:
- description: API referenced in pricing and support pages, but no public contract discovered.
  name: Foodji API
  slug: foodji-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/foodji/plans/foodji-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foodji-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/foodji/llms/foodji-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foodji-llms.txt
- group: other
  href: https://artifacts.apis.io/foodji/hosts/foodji-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foodji-hosts.yml
- group: other
  href: https://artifacts.apis.io/foodji/vendors/foodji-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foodji-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foodji.com/en/legal/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://www.foodji.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foodji.com/legal/datenschutzbestimmungen
- group: commercial
  title: ''
  type: Pricing
  url: https://www-origin.foodji.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.foodji.com/en/press
- group: company
  title: ''
  type: Blog
  url: https://my.foodji.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/foodji
- group: auth
  href: https://artifacts.apis.io/foodji/security/foodji-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foodji-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foodji.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite probing known hosts.
  evidence:
  - status: 302
    url: https://go.foodji.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: 'Foodji is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.prod.website-files.com/63f86c002861cc5420999a1f/6752df8ecc1e5c9c76f64264_Foodji-Open-Graph-Image.jpg
layout: provider
modified: '2026-12-01'
name: Foodji
nav: Providers
network: true
overview: 'Foodji is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mitarbeiterverpflegung, Essensautomat, Full Service, Steuerfreier Essenszuschuss, and Büro.


  Foodji''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Foodji Plans Pricing
  plan_count: 3
  slug: foodji-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.29
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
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
  previous_composite: 17.3
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foodji/foodji-2026-12-08T210350.png
security:
- kind: domain-security
  name: Foodji Domain Security
  slug: foodji-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foodji
tags:
- Mitarbeiterverpflegung
- Essensautomat
- Full Service
- Steuerfreier Essenszuschuss
- Büro
- Produktion
- Logistik
- Krankenhaus
website: https://www.foodji.com
---
