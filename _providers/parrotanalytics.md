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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/parrotanalytics/llms/parrotanalytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parrotanalytics-llms.txt
- group: auth
  href: https://artifacts.apis.io/parrotanalytics/well-known/parrotanalytics-helpcenter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parrotanalytics-helpcenter-security.txt
- group: agent
  href: https://artifacts.apis.io/parrotanalytics/well-known/parrotanalytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parrotanalytics-well-known.yml
- group: other
  href: https://artifacts.apis.io/parrotanalytics/hosts/parrotanalytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parrotanalytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/parrotanalytics/vendors/parrotanalytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parrotanalytics-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.parrotanalytics.com/
- group: auth
  href: https://artifacts.apis.io/parrotanalytics/security/parrotanalytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parrotanalytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parrotanalytics.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://helpcenter.parrotanalytics.com/mcp
  - status: 200
    url: https://www.parrotanalytics.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Parrot Analytics provides data-driven intelligence for media, entertainment and streaming industries, helping investors, studios, producers and platforms de‑risk content decisions and forecast audience demand across global markets. Their analytics platform measures viewership, subscriber likelihood and market trends to inform investment, production and distribution strategies.
image: https://us-west-2.graphassets.com/Am5rKdLUrSZS2vQnL0H52z/resize=fit:max,height:900,width:1600/aWpdtIFdSSyjkOSRXQYE
layout: provider
modified: '2026-12-18'
name: Parrotanalytics
nav: Providers
network: true
overview: 'Parrotanalytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Analytics, Streaming, and Entertainment.


  Parrotanalytics'' developer surface includes documentation and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 9.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parrotanalytics Domain Security
  slug: parrotanalytics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: parrotanalytics
tags:
- Company
- Media
- Analytics
- Streaming
- Entertainment
website: https://www.parrotanalytics.com
---
