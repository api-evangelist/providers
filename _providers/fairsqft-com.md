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
- description: 'Dubai property facts from Dubai Land Department open data: fair price ranges, comparables, rents, trend and forecast.'
  name: FairSqft API
  slug: fairsqft-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/fairsqft-com/conformance/fairsqft-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fairsqft-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fairsqft-com/llms/fairsqft-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fairsqft-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fairsqft-com/hosts/fairsqft-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairsqft-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fairsqft-com/vendors/fairsqft-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fairsqft-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fairsqft.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fairsqft.com/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://fairsqft.com/news/
- group: docs
  title: ''
  type: Documentation
  url: https://fairsqft.com/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://fairsqft.com/developers/
- group: auth
  href: https://artifacts.apis.io/fairsqft-com/security/fairsqft-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairsqft-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fairsqft.com/
created: '2026-11-07'
description: FairSqft provides comprehensive data on home prices, rents, and market trends across Dubai, sourced from registered DLD deals. The platform offers tools for brief battles, allowing brokers to post briefs and receive ranked responses based on actual sales data, helping users make informed real‑estate decisions.
image: https://fairsqft.com/og.png
layout: provider
modified: '2026-11-07'
name: FairSqft
nav: Providers
network: true
overview: 'FairSqft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Dubai, Data, Market Trends, and Housing.


  FairSqft''s developer surface includes documentation, API reference, and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FairSqft Domain Security
  slug: fairsqft-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fairsqft-com
tags:
- Real Estate
- Dubai
- Data
- Market Trends
- Housing
- Company
website: https://fairsqft.com/
---
