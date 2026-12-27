---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: API for Aquaria water generator services
  name: Aquaria API
  slug: aquaria-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aquaria/plans/aquaria-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aquaria-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aquaria/llms/aquaria-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aquaria-llms.txt
- group: agent
  href: https://artifacts.apis.io/aquaria/well-known/aquaria-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aquaria-well-known.yml
- group: other
  href: https://artifacts.apis.io/aquaria/hosts/aquaria-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aquaria-hosts.yml
- group: other
  href: https://artifacts.apis.io/aquaria/vendors/aquaria-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aquaria-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aquaria.world/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aquaria.world/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aquaria.world/legal/price-match-guarantee
- group: company
  title: ''
  type: Blog
  url: https://www.aquaria.world/blog
- group: auth
  href: https://artifacts.apis.io/aquaria/security/aquaria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aquaria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aquaria.world
- group: commercial
  href: https://artifacts.apis.io/aquaria/terms/aquaria-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aquaria-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aquaria/privacy/aquaria-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aquaria-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/aquaria/data-license/aquaria-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aquaria-data-license.yml
coverage:
  checked: 2026-09-26
  detail: No owned OpenAPI or GraphQL spec could be verified for Aquaria; the GraphQL endpoint appears to be a generic Shopify API not specific to Aquaria.
  evidence:
  - status: 200
    url: https://shop.aquaria.world/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-25'
description: Aquaria makes water from thin air—delivering abundant, safe water for your entire home with no pipes, no wells, no PFAS. The company provides atmospheric water generators for residential, commercial, and community use, aiming to solve water scarcity with sustainable technology.
layout: provider
modified: '2026-09-25'
name: Aquaria
nav: Providers
network: true
overview: 'Aquaria is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water Tech, Sustainability, Atmospheric Water, and Cleantech.


  Aquaria''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Aquaria Plans Pricing
  plan_count: 2
  slug: aquaria-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.35
  coverage:
    artifact_dirs: 13
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aquaria/aquaria-2026-10-11T100110.png
security:
- kind: domain-security
  name: Aquaria Domain Security
  slug: aquaria-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aquaria
tags:
- Company
- Water Tech
- Sustainability
- Atmospheric Water
- Cleantech
- Home Tech
website: https://www.aquaria.world
---
