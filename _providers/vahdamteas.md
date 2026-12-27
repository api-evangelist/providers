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
api_count: 1
apis:
- description: GraphQL API for Vahdamteas product data and e‑commerce operations.
  name: Vahdam API
  slug: vahdam-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vahdamteas/llms/vahdamteas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vahdamteas-llms.txt
- group: agent
  href: https://artifacts.apis.io/vahdamteas/well-known/vahdamteas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vahdamteas-well-known.yml
- group: other
  href: https://artifacts.apis.io/vahdamteas/hosts/vahdamteas-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vahdamteas-hosts.yml
- group: other
  href: https://artifacts.apis.io/vahdamteas/vendors/vahdamteas-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vahdamteas-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vahdam.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vahdam.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.vahdam.com/blogs/news
- group: other
  title: ''
  type: Leadership
  url: https://www.vahdam.com/pages/team
- group: auth
  href: https://artifacts.apis.io/vahdamteas/security/vahdamteas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vahdamteas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vahdam.com
created: '2026-12-24'
description: Vahdamteas, operating as VAHDAM® USA, offers premium herbal teas and coffee sourced from India and sold worldwide. The brand emphasizes wellness, scientific backing, and a global presence across 145 countries, aiming to help customers feel alive every day.
image: http://www.vahdam.com/cdn/shop/files/logo_cc2402fc-d613-4c1e-9f20-6cb6d4e4d189.png?v=1616074957&width=2048
layout: provider
modified: '2026-12-24'
name: Vahdamteas
nav: Providers
network: true
overview: Vahdamteas is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tea, Wellness, E-Commerce, and USA.
random_paper: 14
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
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
    discoverability: 76.8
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
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vahdamteas Domain Security
  slug: vahdamteas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vahdamteas
tags:
- Company
- Tea
- Wellness
- E-Commerce
- USA
website: https://www.vahdam.com
---
