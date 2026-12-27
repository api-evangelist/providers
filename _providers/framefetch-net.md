---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: framefetch-net Agentic Access
  operation_count: 19
  slug: framefetch-net-agentic-access
  summary_line: 19 operations · 10 acting
api_count: 1
apis:
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Account API from framefetch-net — 1 operation(s) for account.
  name: framefetch-net Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account profile and balance
    question: What is my current credit balance and spend limits?
  phrasing_ops: 1
  slug: framefetch-net-account-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Batch API from framefetch-net — 1 operation(s) for batch.
  name: framefetch-net Batch API
  phrasing_intents:
  - id: batchExtract
    intent: Extract frames from up to 10 video URLs at once
    question: Can I send up to ten video URLs in one batch extract call?
  phrasing_ops: 1
  slug: framefetch-net-batch-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Billing API from framefetch-net — 2 operation(s) for billing.
  name: framefetch-net Billing API
  phrasing_intents:
  - id: createBillingPortal
    intent: Open the billing portal for saved cards and invoices
    question: How does a customer update their saved card or download invoices?
  - id: configureAutoTopup
    intent: Turn on or off auto-topup
    question: Can I have my balance auto-recharged when it drops below a floor?
  phrasing_ops: 2
  slug: framefetch-net-billing-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Checkout API from framefetch-net — 1 operation(s) for checkout.
  name: framefetch-net Checkout API
  phrasing_intents:
  - id: createCheckout
    intent: Open a hosted checkout for a credit pack
    question: How do I open a hosted checkout for a prepaid credit pack?
  phrasing_ops: 1
  slug: framefetch-net-checkout-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Demo API from framefetch-net — 1 operation(s) for demo.
  name: framefetch-net Demo API
  phrasing_intents:
  - id: demo
    intent: Fetch metadata for a video URL
    question: Can I get video metadata for a TikTok or YouTube link without signing up?
  phrasing_ops: 1
  slug: framefetch-net-demo-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Extract API from framefetch-net — 1 operation(s) for extract.
  name: framefetch-net Extract API
  phrasing_intents:
  - id: extract
    intent: Extract data from a video URL
    question: How do I get a transcript and summary of a video from its URL?
  phrasing_ops: 1
  slug: framefetch-net-extract-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The FrameFetch API API from framefetch-net — 0 operation(s) for framefetch api.
  name: framefetch-net FrameFetch API
  slug: framefetch-net-framefetch-api-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Frames API from framefetch-net — 1 operation(s) for frames.
  name: framefetch-net Frames API
  phrasing_intents:
  - id: getFrames
    intent: Extract frames and transcript from a video URL
    question: How do I get chapter frames and a transcript summary from a video URL?
  phrasing_ops: 1
  slug: framefetch-net-frames-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Healthz API from framefetch-net — 1 operation(s) for healthz.
  name: framefetch-net Healthz API
  phrasing_intents:
  - id: health
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: framefetch-net-healthz-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Keys API from framefetch-net — 1 operation(s) for keys.
  name: framefetch-net Keys API
  phrasing_intents:
  - id: createKey
    intent: Create a self-serve API key
    question: How do I get a free API key for self-serve access?
  phrasing_ops: 1
  slug: framefetch-net-keys-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Metadata API from framefetch-net — 1 operation(s) for metadata.
  name: framefetch-net Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Get metadata and insights for a web page
    question: Can I get metadata and insights for a YouTube video by its URL?
  phrasing_ops: 1
  slug: framefetch-net-metadata-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Platforms API from framefetch-net — 1 operation(s) for platforms.
  name: framefetch-net Platforms API
  phrasing_intents:
  - id: listPlatforms
    intent: Get the capability matrix for each platform
    question: What does each supported platform in Framefetch cover?
  phrasing_ops: 1
  slug: framefetch-net-platforms-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  conformant_ops: 0
  description: The Status API from framefetch-net — 1 operation(s) for status.
  name: framefetch-net Status API
  phrasing_intents:
  - id: getStatus
    intent: Check service and platform health
    question: Is the service up right now?
  phrasing_ops: 1
  slug: framefetch-net-status-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Transcript API from framefetch-net — 1 operation(s) for transcript.
  name: framefetch-net Transcript API
  phrasing_intents:
  - id: getTranscript
    intent: Transcribe a video or audio link
    question: Can I get a transcript of a YouTube video by pasting its URL?
  phrasing_ops: 1
  slug: framefetch-net-transcript-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Usage API from framefetch-net — 1 operation(s) for usage.
  name: framefetch-net Usage API
  phrasing_intents:
  - id: getUsage
    intent: Read usage history over a date range
    question: How much did my account use over the last month?
  phrasing_ops: 1
  slug: framefetch-net-usage-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Watch API from framefetch-net — 2 operation(s) for watch.
  name: framefetch-net Watch API
  phrasing_intents:
  - id: listWatches
    intent: List channel-monitor subscriptions
    question: Which channels am I currently subscribed to for new-video webhooks?
  - id: createWatch
    intent: Subscribe to a channel for new-video webhooks
    question: How do I get a webhook every time a creator posts a new video?
  - id: deleteWatch
    intent: Unsubscribe from a channel-monitor subscription
    question: How do I stop receiving new-video webhooks for a channel?
  phrasing_ops: 3
  slug: framefetch-net-watch-api
- baseURL: https://framefetch.net
  baseurl_source: declared
  description: The Top Up API from framefetch-net — 1 operation(s) for top up.
  name: framefetch-net Top Up API
  phrasing_intents:
  - id: topup
    intent: Top up credit with USDC
    question: How do I add credit to my account with USDC?
  phrasing_ops: 1
  slug: framefetch-net-top-up-api
artifact_total: 34
asyncapis:
- description: ''
  name: Framefetch Net Webhooks
  slug: framefetch-net-webhooks
common:
- group: other
  href: https://artifacts.apis.io/framefetch-net/capabilities/framefetch-net-capability-edges.yml
  title: framefetch-net Business Capability Map
  type: CapabilityMap
  url: capabilities/framefetch-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/framefetch-net/agentic-access/framefetch-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/framefetch-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/framefetch-net/plans/framefetch-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/framefetch-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/framefetch-net/rules/framefetch-net-rules.yml
  title: ''
  type: Spectral
  url: rules/framefetch-net-rules.yml
- group: design
  href: https://artifacts.apis.io/framefetch-net/json-ld/framefetch-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/framefetch-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/framefetch-net/vocabulary/framefetch-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/framefetch-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/framefetch-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/framefetch-net/asyncapi/framefetch-net-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/framefetch-net-webhooks.yml
- group: design
  href: https://artifacts.apis.io/framefetch-net/data-model/framefetch-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/framefetch-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/framefetch-net/errors/framefetch-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/framefetch-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/framefetch-net/conformance/framefetch-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/framefetch-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/framefetch-net/llms/framefetch-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/framefetch-net-llms.txt
- group: build
  href: https://artifacts.apis.io/framefetch-net/mcp/framefetch-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/framefetch-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/framefetch-net/mcp/framefetch-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/framefetch-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/framefetch-net/well-known/framefetch-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/framefetch-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/framefetch-net/hosts/framefetch-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/framefetch-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/framefetch-net/vendors/framefetch-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/framefetch-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/framefetch-net/packages/framefetch-net-packages.yml
  title: ''
  type: SDKs
  url: packages/framefetch-net-packages.yml
- group: build
  href: https://artifacts.apis.io/framefetch-net/packages/framefetch-net-packages.yml
  title: ''
  type: Packages
  url: packages/framefetch-net-packages.yml
- group: auth
  href: https://artifacts.apis.io/framefetch-net/authentication/framefetch-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/framefetch-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/framefetch-net/security/framefetch-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/framefetch-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://framefetch.net/
- group: docs
  title: ''
  type: Documentation
  url: https://framefetch.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://framefetch.net/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://framefetch.net/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://framefetch.net/how-to
- group: operate
  title: ''
  type: Support
  url: https://framefetch.net/status
created: '2026-10-30'
description: FrameFetch provides a video data API designed for AI agents, offering transcript, metadata, frame extraction, and on-screen text OCR from social video URLs such as YouTube, TikTok, Reddit, Instagram, and Pinterest. The service is agent‑first, supporting REST, MCP, and OpenAPI interfaces, with a free tier allowing limited calls per day and paid usage priced per call. It aims to simplify video content analysis for developers building AI applications.
finops:
- has_sources: true
  method: derived
  name: framefetch-net Finops
  primary_unit: ''
  service_category: ''
  slug: framefetch-net-finops
  template: true
image: https://framefetch.net/og.svg
json_schemas:
- name: AccountSummary
  property_count: 7
  slug: framefetch-net-account-summary
- name: BatchRequest
  property_count: 2
  slug: framefetch-net-batch-request
- name: BatchResult
  property_count: 1
  slug: framefetch-net-batch-result
- name: ExtractRequest
  property_count: 8
  slug: framefetch-net-extract-request
- name: ExtractResult
  property_count: 15
  slug: framefetch-net-extract-result
- name: UsageResult
  property_count: 2
  slug: framefetch-net-usage-result
- name: WatchRequest
  property_count: 2
  slug: framefetch-net-watch-request
jsonld:
- class_count: 18
  name: Framefetch Net Context
  property_count: 70
  slug: framefetch-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at framefetch.net.
  name: framefetch-net MCP Server
  slug: framefetch-net-mcp-yml
modified: '2026-10-30'
name: framefetch-net
nav: Providers
network: true
overview: 'framefetch-net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Batch API, Billing API, and 14 more. Tagged areas include Company, Video, Artificial Intelligence, Data API, and Media.


  The framefetch-net catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  framefetch-net''s developer surface includes authentication, documentation, API reference, pricing, getting-started guide, support, and 21 more developer resources.'
plans:
- name: framefetch-net Plans Pricing
  plan_count: 6
  slug: framefetch-net-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: framefetch-net API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 1
  slug: framefetch-net-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.11
  coverage:
    artifact_dirs: 32
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/framefetch-net/framefetch-net-2026-11-03T132320.png
security:
- kind: authentication
  name: framefetch-net Authentication
  slug: framefetch-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: framefetch-net Domain Security
  slug: framefetch-net-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: framefetch-net-extract-video-data
  slug: framefetch-net-extract-video-data
  url: https://artifacts.apis.io/framefetch-net/skills/framefetch-net-extract-video-data.md
slug: framefetch-net
tags:
- Company
- Video
- Artificial Intelligence
- Data API
- Media
website: https://framefetch.net/
---
