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
  href: https://artifacts.apis.io/dedcool/llms/dedcool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dedcool-llms.txt
- group: agent
  href: https://artifacts.apis.io/dedcool/well-known/dedcool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dedcool-well-known.yml
- group: other
  href: https://artifacts.apis.io/dedcool/hosts/dedcool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dedcool-hosts.yml
- group: other
  href: https://artifacts.apis.io/dedcool/vendors/dedcool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dedcool-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dedcool.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dedcool.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://dedcool.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/dedcool/security/dedcool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dedcool-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dedcool.com
coverage:
  checked: '2026-11-30'
  detail: GraphQL endpoint requires a query payload and returns errors without a query, indicating authentication gating.
  evidence:
  - status: 200
    url: https://dedcool.com/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-30'
description: Dedcool is an e‑commerce brand selling fragrance and home‑care products. The website presents a catalog of scented items, offers a rewards program, and provides standard policies such as Terms of Service and Privacy Policy. The About page describes the brand’s focus on scent‑based lifestyle products and includes contact and career information.
layout: provider
modified: '2026-11-30'
name: Dedcool
nav: Providers
network: true
overview: Dedcool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fragrance, Laundry, and Body Care.
random_paper: 10
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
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
security:
- kind: domain-security
  name: Dedcool Domain Security
  slug: dedcool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dedcool
tags:
- Fragrance
- Laundry
- Body Care
website: https://dedcool.com
---
