---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Ring Partner API (Amazon Vision API / AVA) lets certified Ring Appstore partners access Ring device data and media on behalf of consenting users: list and inspect devices, read status/capabilities'
  name: Ring Partner API
  slug: ring-partner-api
artifact_total: 6
asyncapis:
- description: ''
  name: Ring Webhooks
  slug: ring-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.ring.com/feed/
- group: company
  title: ''
  type: Website
  url: https://ring.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ring.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.amazon.com/docs/ring/api-documentation.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.amazon.com/docs/ring/api-documentation.html#endpoint-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/docs/ring/get-started.html
- group: agent
  href: https://artifacts.apis.io/ring/mcp/ring-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ring-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ring/authentication/ring-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ring-authentication.yml
- group: design
  href: https://artifacts.apis.io/ring/asyncapi/ring-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ring-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ring/errors/ring-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ring-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ring/conventions/ring-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ring-conventions.yml
- group: design
  href: https://artifacts.apis.io/ring/conventions/ring-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ring-conventions.yml
- group: design
  href: https://artifacts.apis.io/ring/lifecycle/ring-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ring-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ring.com/
- group: design
  href: https://artifacts.apis.io/ring/conformance/ring-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ring-conformance.yml
- group: design
  href: https://artifacts.apis.io/ring/data-model/ring-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ring-data-model.yml
- group: build
  href: https://artifacts.apis.io/ring/packages/ring-packages.yml
  title: ''
  type: Packages
  url: packages/ring-packages.yml
- group: agent
  href: https://artifacts.apis.io/ring/llms/ring-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ring-llms.txt
- group: agent
  href: https://artifacts.apis.io/ring/well-known/ring-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ring-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ring/well-known/ring-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ring-security.txt
- group: auth
  href: https://artifacts.apis.io/ring/security/ring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ring-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ring/security/ring-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ring-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://ring.com/.well-known/security.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.amazon.com/docs/ring/release-notes.html
- group: operate
  title: ''
  type: Support
  url: https://support.ring.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.ring.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://ring.com/protect-plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ring.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ring.com/terms
- group: other
  title: ''
  type: Store
  url: https://ring.com/appstore
- group: commercial
  href: https://artifacts.apis.io/ring/terms/ring-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ring-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ring/privacy/ring-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ring-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ring/eligibility/ring-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ring-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ring/ai-preferences/ring-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ring-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ring/data-license/ring-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ring-data-license.yml
created: '2026-07-17'
description: Ring is an Amazon home-security company (doorbells, cameras, alarm systems, and the Ring Protect subscription) that in 2026 launched the Ring Developer platform and Ring Appstore. Third-party developers can build video-powered apps against the Ring Partner API — a REST API served from api.amazonvision.com (Amazon Vision API / AVA) that follows the JSON:API format and is secured with OAuth 2.0 one-way account linking. The API exposes device discovery, device status/capabilities/location/configurations, event history, WebRTC/WHEP live video, media clip and image downloads, subscription queries, and a webhook event surface (motion, button press, device online/offline, subscription changes). Ring also publishes a remote Model Context Protocol (MCP) server backed by an Amazon Bedrock Knowledge Base so AI coding assistants can query the documentation while building integrations, and publishes a HackerOne bug-bounty via a /.well-known/security.txt.
image: https://developer.ring.com/og-image.png
layout: provider
mcp_servers:
- description: The Ring Appstore Knowledge MCP Server is a remote Model Context Protocol server backed by an Amazon Bedrock Knowledge Base. It connects an AI coding assistant (Kiro, Cursor, Cline, Claude Desktop) to
  name: Ring MCP Server
  slug: ring-appstore-knowledge-mcp-server
modified: '2026-10-06'
name: Ring
nav: Providers
network: true
overview: 'Ring is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Security, Smart Home, IoT, and Video.


  The Ring catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Ring''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 28 more developer resources.'
random_paper: 32
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 42.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.91
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 44.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ring/ring-2026-08-17T081710.png
security:
- kind: authentication
  name: Ring Authentication
  slug: ring-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Ring Domain Security
  slug: ring-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ring Vulnerability Disclosure
  slug: ring-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: ring
tags:
- Company
- Home Security
- Smart Home
- IoT
- Video
- Camera
- Doorbells
- Webhook
- WebRTC
- Amazon
- Developer Platform
- MCP
website: https://ring.com
---
