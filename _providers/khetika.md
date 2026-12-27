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
- description: GraphQL API providing access to Khetika data.
  name: Khetika GraphQL API
  slug: khetika-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/khetika/llms/khetika-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/khetika-llms.txt
- group: agent
  href: https://artifacts.apis.io/khetika/well-known/khetika-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/khetika-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.khetika.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.khetika.com/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.khetika.com/account/login
- group: other
  href: https://artifacts.apis.io/khetika/hosts/khetika-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/khetika-hosts.yml
- group: other
  href: https://artifacts.apis.io/khetika/vendors/khetika-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/khetika-vendors.yml
- group: auth
  href: https://artifacts.apis.io/khetika/security/khetika-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khetika-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://khetika.com/
created: '2026-12-05'
description: 'Khetika is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: http://www.khetika.com/cdn/shop/files/khetika_0a4b0f9e-ed88-44c0-a620-defb9c41355a.png?v=1686797890
layout: provider
modified: '2026-12-05'
name: Khetika
nav: Providers
network: true
overview: Khetika is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Spices, Dry Fruits, and Nuts & Seeds.
random_paper: 17
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/khetika/khetika-2026-12-08T222718.png
security:
- kind: domain-security
  name: Khetika Domain Security
  slug: khetika-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: khetika
tags:
- Spices
- Dry Fruits
- Nuts & Seeds
website: https://khetika.com/
---
