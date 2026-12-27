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
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Vacation wholesale operations.
  name: Vacation Wholesale API
  slug: vacation-wholesale-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vacation/llms/vacation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vacation-llms.txt
- group: agent
  href: https://artifacts.apis.io/vacation/well-known/vacation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vacation-well-known.yml
- group: other
  href: https://artifacts.apis.io/vacation/hosts/vacation-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vacation-hosts.yml
- group: other
  href: https://artifacts.apis.io/vacation/vendors/vacation-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vacation-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vacation.inc/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vacation.inc/privacy-policy
- group: auth
  href: https://artifacts.apis.io/vacation/security/vacation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vacation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vacation.inc
created: '2026-12-24'
description: Vacation® is a lifestyle brand specializing in premium sunscreen and fragrance products. Founded with a focus on delivering the world’s best‑smelling sunscreen, Vacation offers a range of SPF‑30 creams, gels, and oils, as well as scented body care items. The company emphasizes free shipping on orders over $45, HSA/FSA payment options, and a vibrant, beach‑inspired aesthetic. Its online presence includes an e‑commerce storefront, blog features, and active social media channels, positioning Vacation as a modern, consumer‑focused brand rather than a technology or API provider.
image: https://cdn.sanity.io/images/kie4hq77/production/cc8d0c0f162278a79434dde0a3d923a9ae7f99f5-1200x630.jpg
layout: provider
modified: '2026-12-24'
name: Vacation
nav: Providers
network: true
overview: Vacation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sunscreen, Beauty, E-Commerce, and Lifestyle.
random_paper: 13
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vacation Domain Security
  slug: vacation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vacation
tags:
- Company
- Sunscreen
- Beauty
- E-Commerce
- Lifestyle
website: https://vacation.inc
---
