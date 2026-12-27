---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Live Earnings Agentic Access
  operation_count: 13
  slug: live-earnings-com-agentic-access
  summary_line: 13 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://live-earnings.com
  baseurl_source: declared
  description: Session tokens for browser stream access.
  name: Live Earnings Auth API
  slug: live-earnings-com-auth-api
- baseURL: https://live-earnings.com
  baseurl_source: declared
  description: A company's key metrics across its calls — actuals, every guide, our calculations, each figure with its source.
  name: Live Earnings Companies API
  slug: live-earnings-com-companies-api
- baseURL: https://live-earnings.com
  baseurl_source: declared
  description: Event log backfill.
  name: Live Earnings Events API
  slug: live-earnings-com-events-api
- baseURL: https://live-earnings.com
  baseurl_source: declared
  description: Call metadata + roster.
  name: Live Earnings Meta API
  slug: live-earnings-com-meta-api
- baseURL: https://live-earnings.com
  baseurl_source: declared
  description: 'OPERATOR-ONLY endpoints (`x-audience: operator`), documented so the contract is on record. They need the ingest or operator token, not a subscriber key, and subscriber SDKs do not wrap them.'
  name: Live Earnings Operator API
  slug: live-earnings-com-operator-api
- baseURL: https://live-earnings.com
  baseurl_source: declared
  description: The report API from Live Earnings — 1 operation(s) for report.
  name: Live Earnings Report API
  slug: live-earnings-com-report-api
- baseURL: https://live-earnings.com
  baseurl_source: declared
  description: Phase boundaries (section accordion data).
  name: Live Earnings Sections API
  slug: live-earnings-com-sections-api
artifact_total: 20
asyncapis:
- description: Server-Sent Event channels for live, attributed earnings-call transcripts. Each channel is a unidirectional HTTP stream — the client opens a GET and the server pushes `event:` / `data:` framed message
  name: Live Earnings — Streaming Channels
  slug: live-earnings-com-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/live-earnings-com/capabilities/live-earnings-com-capability-edges.yml
  title: Live Earnings Business Capability Map
  type: CapabilityMap
  url: capabilities/live-earnings-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/live-earnings-com/agentic-access/live-earnings-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/live-earnings-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/live-earnings-com/rules/live-earnings-com-rules.yml
  title: ''
  type: Spectral
  url: rules/live-earnings-com-rules.yml
- group: design
  href: https://artifacts.apis.io/live-earnings-com/json-ld/live-earnings-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/live-earnings-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/live-earnings-com/vocabulary/live-earnings-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/live-earnings-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/live-earnings-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/live-earnings-com/data-model/live-earnings-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/live-earnings-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/live-earnings-com/errors/live-earnings-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/live-earnings-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/live-earnings-com/conformance/live-earnings-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/live-earnings-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/live-earnings-com/llms/live-earnings-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/live-earnings-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/live-earnings-com/well-known/live-earnings-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/live-earnings-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/live-earnings-com/hosts/live-earnings-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/live-earnings-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/live-earnings-com/vendors/live-earnings-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/live-earnings-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/live-earnings-com/packages/live-earnings-com-packages.yml
  title: ''
  type: SDKs
  url: packages/live-earnings-com-packages.yml
- group: build
  href: https://artifacts.apis.io/live-earnings-com/packages/live-earnings-com-packages.yml
  title: ''
  type: Packages
  url: packages/live-earnings-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/live-earnings-com/authentication/live-earnings-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/live-earnings-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/live-earnings-com/security/live-earnings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/live-earnings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://live-earnings.com/
- group: docs
  title: ''
  type: Documentation
  url: https://live-earnings.com/live/docs
- group: docs
  title: ''
  type: APIReference
  url: https://live-earnings.com/live/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://live-earnings.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://live-earnings.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://live-earnings.com/support
created: '2026-11-17'
description: Live Earnings provides a live-attributed earnings call transcription service via an API and SDKs. It streams spoken words from earnings calls in real time, attributing each speaker, enabling developers to build alerts, sentiment analysis, and trading tools. The platform offers Python and TypeScript SDKs, detailed documentation, and supports enterprise integrations for real‑time market intelligence.
json_schemas:
- name: CallMeta
  property_count: 20
  slug: live-earnings-com-call-meta
- name: CallRelease
  property_count: 6
  slug: live-earnings-com-call-release
- name: FocusSets
  property_count: 2
  slug: live-earnings-com-focus-sets
- name: KeyMetricsPayload
  property_count: 8
  slug: live-earnings-com-key-metrics-payload
- name: MetricHistory
  property_count: 6
  slug: live-earnings-com-metric-history
- name: Report
  property_count: 4
  slug: live-earnings-com-report
jsonld:
- class_count: 20
  name: Live Earnings Com Context
  property_count: 73
  slug: live-earnings-com-context
layout: provider
modified: '2026-11-17'
name: Live Earnings
nav: Providers
network: true
overview: 'Live Earnings publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Companies API, Events API, and 4 more. Tagged areas include Earnings Calls, Live Transcript, SDK, and Trading Desk.


  The Live Earnings catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Live Earnings'' developer surface includes authentication, documentation, API reference, support, and 19 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Live Earnings API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: live-earnings-com-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.01
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 45.8
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/live-earnings-com/live-earnings-com-2026-12-08T224949.png
security:
- kind: authentication
  name: Live Earnings Authentication
  slug: live-earnings-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Live Earnings Domain Security
  slug: live-earnings-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: live-earnings-com-main
  slug: live-earnings-com-main
  url: https://artifacts.apis.io/live-earnings-com/skills/live-earnings-com-main.md
slug: live-earnings-com
tags:
- Earnings Calls
- Live Transcript
- SDK
- Trading Desk
website: https://live-earnings.com/
---
