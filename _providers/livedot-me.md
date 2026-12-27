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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Live tracking API documented at livedot.me/guides, providing MCP endpoint at livedot.me/mcp. No OpenAPI spec found.
  name: livedot API
  slug: livedot-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/livedot-me/llms/livedot-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livedot-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/livedot-me/well-known/livedot-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livedot-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/livedot-me/hosts/livedot-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livedot-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/livedot-me/vendors/livedot-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livedot-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livedot.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livedot.me/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://livedot.me/guides/
- group: operate
  title: ''
  type: ChangeLog
  url: https://livedot.me/changelog/
- group: auth
  href: https://artifacts.apis.io/livedot-me/security/livedot-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livedot-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livedot.me/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found despite documentation pages.
  evidence:
  - status: 0
    url: https://api.livedot.me/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: livedot is a platform that aggregates live tracking data for cyclists, runners, and adventurers across multiple events. It provides a free MCP server at https://livedot.me/mcp that can be integrated with AI assistants like ChatGPT and Claude to query live race positions, club information, and coach availability. The service offers demos such as Windline 1000 km cycling challenge and RunFast 200 km running challenge, supports Garmin devices, and does not require user accounts or ads.
image: https://livedot.me/img/og-home.jpg
layout: provider
modified: '2026-11-17'
name: livedot
nav: Providers
network: true
overview: 'livedot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Live Tracking, Sports, AI Integration, and Garmin.


  livedot''s developer surface includes documentation, changelog, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livedot-me/livedot-me-2026-12-08T225002.png
security:
- kind: domain-security
  name: livedot Domain Security
  slug: livedot-me-domain-security
  summary_line: TLSv1.3 · HSTS
slug: livedot-me
tags:
- Company
- Live Tracking
- Sports
- AI Integration
- Garmin
- Event
website: https://livedot.me/
---
