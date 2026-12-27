---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for automating live streaming, scheduling and multistream management.
  name: Automation API
  slug: automation-api
- description: Upstream.so API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Upstream.so API
  slug: upstream-so-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/upstream-so/capabilities/upstream-so-capability-edges.yml
  title: Upstream.so Business Capability Map
  type: CapabilityMap
  url: capabilities/upstream-so-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/upstream-so/plans/upstream-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upstream-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/upstream-so/rules/upstream-so-rules.yml
  title: ''
  type: Spectral
  url: rules/upstream-so-rules.yml
- group: design
  href: https://artifacts.apis.io/upstream-so/json-ld/upstream-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/upstream-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/upstream-so/vocabulary/upstream-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/upstream-so-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/upstream-so/data-model/upstream-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upstream-so-data-model.yml
- group: design
  href: https://artifacts.apis.io/upstream-so/conformance/upstream-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upstream-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upstream-so/llms/upstream-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upstream-so-llms.txt
- group: auth
  href: https://artifacts.apis.io/upstream-so/well-known/upstream-so-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upstream-so-security.txt
- group: agent
  href: https://artifacts.apis.io/upstream-so/well-known/upstream-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upstream-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/upstream-so/hosts/upstream-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upstream-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/upstream-so/vendors/upstream-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upstream-so-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upstream.so/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.upstream.so
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upstream.so/
- group: auth
  title: ''
  type: Security
  url: https://upstream.so/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upstream.so/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://upstream.so/pricing/
- group: start
  title: ''
  type: Login
  url: https://studio.upstream.so/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://upstream.so/blog/category/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://upstream.so/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://upstream.so/blog/live-streaming-encoder/
- group: docs
  title: ''
  type: Documentation
  url: https://help.upstream.so/
- group: docs
  title: ''
  type: APIReference
  url: https://studio.upstream.so/docs/api
- group: auth
  href: https://artifacts.apis.io/upstream-so/security/upstream-so-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upstream-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upstream-so/security/upstream-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upstream-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upstream.so/
coverage:
  checked: '2026-11-27'
  detail: Documentation is only available as HTML blog guides without a machine‑readable spec.
  evidence:
  - status: 200
    url: https://upstream.so/blog/category/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Upstream.so provides cloud live streaming software that enables users to run 24/7 channels, schedule pre‑recorded streams, and multistream to up to ten platforms from a browser or OBS. Founded in 2023 in Zagreb, Croatia, the service offers a single‑price model per stream slot, with free and paid plans, and includes features such as live‑studio apps, RTMP server, chat, overlays, and an automation API for creating and controlling streams programmatically.
image: https://upstream.so/dist/themes/upstream/images/social/upstream-go-live-stay-live-2026-09.jpg
json_schemas:
- name: PatchApiV1StreamsStreamidCalendarRequest
  property_count: 2
  slug: upstream-so-patch-api-v1-streams-streamid-calendar-request
- name: PostApiV1StreamsStreamidCalendarBlocksRequest
  property_count: 2
  slug: upstream-so-post-api-v1-streams-streamid-calendar-blocks-request
- name: PostStreamsRequest
  property_count: 12
  slug: upstream-so-post-streams-request
- name: PostStreamsResponse
  property_count: 8
  slug: upstream-so-post-streams-response
jsonld:
- class_count: 4
  name: Upstream So Context
  property_count: 23
  slug: upstream-so-context
layout: provider
modified: '2026-11-27'
name: Upstream.so
nav: Providers
network: true
overview: 'Upstream.so is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Live Streaming, Cloud Software, and Multistream.


  The Upstream.so catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Upstream.so''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, API reference, and 20 more developer resources.'
plans:
- name: Upstream.so Plans Pricing
  plan_count: 5
  slug: upstream-so-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Upstream.so API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: upstream-so-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 40.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upstream.so Domain Security
  slug: upstream-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Upstream.so Vulnerability Disclosure
  slug: upstream-so-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: upstream-so
tags:
- Company
- Live Streaming
- Cloud Software
- Multistream
website: https://upstream.so/
---
