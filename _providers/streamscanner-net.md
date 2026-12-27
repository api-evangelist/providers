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
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/streamscanner-net/llms/streamscanner-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streamscanner-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/streamscanner-net/well-known/streamscanner-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/streamscanner-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/streamscanner-net/hosts/streamscanner-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/streamscanner-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/streamscanner-net/vendors/streamscanner-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/streamscanner-net-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://streamscanner.net/login
- group: auth
  href: https://artifacts.apis.io/streamscanner-net/security/streamscanner-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamscanner-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streamscanner.net/
- group: docs
  title: ''
  type: APIReference
  url: https://streamscanner.net/api/auth/twitch
- group: start
  title: ''
  type: GettingStarted
  url: https://streamscanner.net/features
- group: company
  title: ''
  type: Blog
  url: https://streamscanner.net/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streamscanner.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streamscanner.net/terms
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract found on the provider's API host.
  evidence:
  - status: error
    url: https://api.streamscanner.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: StreamScanner provides real‑time Twitch analytics, tracking follows, subs, bits, raids, chats and whispers via Twitch EventSub webhooks. Streamers get a unified dashboard, optional Patreon/Kofi integration, and can export data via API. The service emphasizes privacy, encryption at rest, and user‑controlled data deletion.
image: https://streamscanner.net/og-image.png
layout: provider
modified: '2026-11-25'
name: StreamScanner
nav: Providers
network: true
overview: 'StreamScanner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Twitch, Analytics, Streamer, Dashboards, and Event Sub.


  StreamScanner''s developer surface includes API reference, getting-started guide, engineering blog, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StreamScanner Domain Security
  slug: streamscanner-net-domain-security
  summary_line: TLSv1.3 · HSTS
slug: streamscanner-net
tags:
- Twitch
- Analytics
- Streamer
- Dashboards
- Event Sub
website: https://streamscanner.net/
---
