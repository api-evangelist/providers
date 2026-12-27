---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ZoningVerdict API providing zoning data and address resolution.
  name: ZoningVerdict API
  slug: zoningverdict-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/zoningverdict-com/plans/zoningverdict-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoningverdict-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zoningverdict-com/conformance/zoningverdict-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoningverdict-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoningverdict-com/llms/zoningverdict-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoningverdict-com-llms.txt
- group: other
  href: https://artifacts.apis.io/zoningverdict-com/a2a/zoningverdict-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zoningverdict-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/zoningverdict-com/hosts/zoningverdict-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoningverdict-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zoningverdict-com/vendors/zoningverdict-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoningverdict-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zoningverdict.com/q/privacy-fence-corner-lot-rochester-hills
- group: operate
  title: ''
  type: ChangeLog
  url: https://zoningverdict.com/changelog
- group: auth
  href: https://artifacts.apis.io/zoningverdict-com/authentication/zoningverdict-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoningverdict-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoningverdict-com/security/zoningverdict-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoningverdict-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zoningverdict.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zoningverdict.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://zoningverdict.com/preflight
- group: commercial
  title: ''
  type: Pricing
  url: https://zoningverdict.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zoningverdict.com/terms
created: '2026-11-29'
description: ZoningVerdict provides a platform that compiles public zoning regulations into cited, versioned, and monitored preliminary paths. Users can enter an address and project intent to receive a detailed zoning path with citations, helping architects, developers, and planners verify compliance before design. The service offers free coverage checks, paid preflight analyses, and ongoing monitoring of zoning rule changes.
layout: provider
modified: '2026-11-29'
name: ZoningVerdict
nav: Providers
network: true
overview: 'ZoningVerdict is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Zoning, Real Estate, Planning, and Data.


  ZoningVerdict''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, and 10 more developer resources.'
plans:
- name: ZoningVerdict Plans Pricing
  plan_count: 3
  slug: zoningverdict-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ZoningVerdict Authentication
  slug: zoningverdict-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: ZoningVerdict Domain Security
  slug: zoningverdict-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zoningverdict-com
tags:
- Zoning
- Real Estate
- Planning
- Data
website: https://zoningverdict.com/
---
