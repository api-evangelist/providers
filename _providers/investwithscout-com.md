---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/investwithscout-com/hosts/investwithscout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/investwithscout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/investwithscout-com/vendors/investwithscout-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/investwithscout-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/investwithscout-com/security/investwithscout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/investwithscout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://investwithscout.com/
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract could be found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.investwithscout.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: ELV8, operating under the brand Invest With Scout, is a venture-backed fintech platform that connects accredited investors with curated private market investment opportunities. The company focuses on simplifying access to alternative assets, providing detailed due diligence, and leveraging technology to streamline the investment process. ELV8 aims to democratize private market participation while maintaining compliance and security standards for its users.
layout: provider
modified: '2026-10-29'
name: ELV8
nav: Providers
network: true
overview: ELV8 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Investment, Private-Market, Accredited Investors, and Platform.
plans:
- name: ELV8 Plans Pricing
  plan_count: 0
  slug: investwithscout-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: ELV8 Rate Limits
  slug: investwithscout-com-rate-limits
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
  previous_composite: 2.6
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ELV8 Authentication
  slug: investwithscout-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ELV8 Domain Security
  slug: investwithscout-com-domain-security
  summary_line: DNSSEC · DMARC
slug: investwithscout-com
tags:
- Fintech
- Investment
- Private-Market
- Accredited Investors
- Platform
- Company
website: https://investwithscout.com/
---
