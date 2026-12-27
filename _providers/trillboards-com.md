---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 102
  human_in_the_loop: 3
  name: Trillboards Agentic Access
  operation_count: 240
  slug: trillboards-com-agentic-access
  summary_line: 240 operations · 102 acting · 3 human-in-the-loop
api_count: 6
apis:
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Ad serving endpoints
  name: Trillboards Ads API
  slug: trillboards-com-ads-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Self-service registration for AI agents and automated systems. Agents can register without human intervention, receive an API key and sandbox screens, and begin making API calls immediately within fre
  name: Trillboards Agent Registration API
  slug: trillboards-com-agent-registration-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: AI-agent discovery documents and transports
  name: Trillboards AI Discovery API
  slug: trillboards-com-ai-discovery-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Analytics and reporting
  name: Trillboards Analytics API
  slug: trillboards-com-analytics-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Raw machine-readable specs for each public API surface
  name: Trillboards API Catalog API
  slug: trillboards-com-api-catalog-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Attention-verified impression metrics from FEIN edge AI. Only Trillboards provides deterministic attention data in DOOH — measured by on-device computer vision, not estimated.
  name: Trillboards Attention Metrics API
  slug: trillboards-com-attention-metrics-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Advanced audience analytics including live data, heatmaps, lookalike screens, and predictions. Some endpoints require Developer or Enterprise tier access.
  name: Trillboards Audience Intelligence API
  slug: trillboards-com-audience-intelligence-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: 'Custom audience segment targeting for programmatic campaigns. Create segments based on demographics, venue type, geography, and audience behavior. Match segments to screens and generate targeted VAST '
  name: Trillboards Audience Segments API
  slug: trillboards-com-audience-segments-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Video cache and bandwidth savings telemetry
  name: Trillboards Bandwidth Telemetry API
  slug: trillboards-com-bandwidth-telemetry-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: High-volume impression tracking with cryptographic proof generation. Designed for partners with 10,000+ screens who need efficient batch reporting. Each impression receives an Ed25519 signature for th
  name: Trillboards Batch Tracking API
  slug: trillboards-com-batch-tracking-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: OpenRTB 2.6 DOOH bid request with Trillboards extensions
  name: Trillboards Bid Request Schema API
  slug: trillboards-com-bid-request-schema-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Usage-based billing and credit management. Trillboards uses a pay-per-use model with generous free tiers. No subscriptions required. When free tier limits are exceeded, endpoints return 402 Payment Re
  name: Trillboards Billing API
  slug: trillboards-com-billing-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Campaign-level attribution summaries, timeseries, heatmaps, and journey funnels
  name: Trillboards Campaign Attribution API
  slug: trillboards-com-campaign-attribution-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Content management for partner screens
  name: Trillboards CMS API
  slug: trillboards-com-cms-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Export exposed audience cohorts (MAID lists) to DSPs for retargeting activation
  name: Trillboards Cohort Export API
  slug: trillboards-com-cohort-export-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: SDK partner dashboard API for earnings, screen health, and analytics. Provides pre-aggregated data optimized for embedding in partner dashboards.
  name: Trillboards Connect Dashboard API
  slug: trillboards-com-connect-dashboard-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Creative-level performance attribution — which creative x venue x daypart x weather combination drives the most conversions
  name: Trillboards Creative Attribution API
  slug: trillboards-com-creative-attribution-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Experimentation and creative performance analytics
  name: Trillboards Creative Intelligence API
  slug: trillboards-com-creative-intelligence-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Manual review and creative history endpoints
  name: Trillboards Creative Review API
  slug: trillboards-com-creative-review-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Multi-touch attribution, cross-channel journeys, and per-channel ROAS across DOOH, mobile, web, and store
  name: Trillboards Cross-Channel Attribution API
  slug: trillboards-com-cross-channel-attribution-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Dashboard overview and screen-level analytics
  name: Trillboards Dashboard API
  slug: trillboards-com-dashboard-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Device registration and management
  name: Trillboards Devices API
  slug: trillboards-com-devices-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Earnings, transactions, and payout management
  name: Trillboards Earnings API
  slug: trillboards-com-earnings-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Cross-channel event ingestion — DSP postbacks, conversion pixels, transaction data
  name: Trillboards Event Ingestion API
  slug: trillboards-com-event-ingestion-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Completion, heartbeat, performance, and event analytics
  name: Trillboards Event Tracking API
  slug: trillboards-com-event-tracking-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Server-Sent Events (SSE) for real-time event streaming. Subscribe to live events from your screens including audience updates, device status changes, and impression notifications. Maximum 5 concurrent
  name: Trillboards Events API
  slug: trillboards-com-events-api
- baseURL: https://api.trillboards.com/v1/advertiser/proof
  baseurl_source: declared
  description: Batch export proofs
  name: Trillboards Export API
  slug: trillboards-com-export-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: FEIN edge AI analytics and readiness reporting
  name: Trillboards FEIN Analytics API
  slug: trillboards-com-fein-analytics-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: FEIN webhook registration and SSE streaming
  name: Trillboards FEIN Webhooks API
  slug: trillboards-com-fein-webhooks-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Fleet-wide device management for partners with large screen networks. Push commands, update settings, and view analytics across your entire fleet. Supports filtering by venue type, country, and specif
  name: Trillboards Fleet Management API
  slug: trillboards-com-fleet-management-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Impression, proof-of-play, and viewability collection
  name: Trillboards Impression Tracking API
  slug: trillboards-com-impression-tracking-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Impression tracking
  name: Trillboards Impressions API
  slug: trillboards-com-impressions-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Bayesian uplift measurement with geo-holdout experiments, ghost ads, and propensity matching
  name: Trillboards Incrementality API
  slug: trillboards-com-incrementality-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Intent-based pricing catalog for audience purchase intent signals. Browse intent categories and get real-time intent pricing for screens based on live audience signals (speech, emotion, behavior).
  name: Trillboards Intent Catalog API
  slug: trillboards-com-intent-catalog-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Interaction and QR scan analytics
  name: Trillboards Interaction Tracking API
  slug: trillboards-com-interaction-tracking-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Human-readable interactive documentation
  name: Trillboards Interactive Documentation API
  slug: trillboards-com-interactive-documentation-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: White-label network configuration for content preferences, waterfall settings, and branding
  name: Trillboards Network Config API
  slug: trillboards-com-network-config-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: OMSDK verification session and reporting routes
  name: Trillboards OMSDK API
  slug: trillboards-com-omsdk-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Partner account management
  name: Trillboards Partners API
  slug: trillboards-com-partners-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Core OpenRTB bidding and win-notification flows
  name: Trillboards Programmatic Bidding API
  slug: trillboards-com-programmatic-bidding-api
- baseURL: https://api.trillboards.com/v1/advertiser/proof
  baseurl_source: declared
  description: Retrieve signed proof-of-play records
  name: Trillboards Proofs API
  slug: trillboards-com-proofs-api
- baseURL: https://api.trillboards.com/v1/advertiser/proof
  baseurl_source: declared
  description: Public key for signature verification (no auth required)
  name: Trillboards Public Key API
  slug: trillboards-com-public-key-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Testing tools for partner API integration. Create sandbox screens, generate test events, and validate webhook integrations without affecting production data. Sandbox data expires after 24 hours.
  name: Trillboards Sandbox API
  slug: trillboards-com-sandbox-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: Signal quality, freshness, and methodology transparency endpoints
  name: Trillboards Signal Transparency API
  slug: trillboards-com-signal-transparency-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Stripe Connect integration for partner payouts. Create a Stripe Connect account, complete onboarding, and receive payouts directly to your bank account. Minimum payout is $5.00.
  name: Trillboards Stripe Connect API
  slug: trillboards-com-stripe-connect-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Team member management for partner organizations
  name: Trillboards Team API
  slug: trillboards-com-team-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: API usage tracking, rate limit status, and usage dashboards
  name: Trillboards Usage API
  slug: trillboards-com-usage-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Direct VAST integration endpoints for partners who want to fetch ads directly from Google Ad Manager. This is the recommended approach for enterprise partners with existing video players. Partners cac
  name: Trillboards VAST Integration API
  slug: trillboards-com-vast-integration-api
- baseURL: https://api.trillboards.com
  baseurl_source: declared
  description: VAST request outcome telemetry, creative blocklists, and cache analytics
  name: Trillboards VAST Telemetry API
  slug: trillboards-com-vast-telemetry-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: 'Real-world venue intelligence from CTV audience sensing. Access foot traffic patterns, atmosphere data, nearby venues, and network-wide trends. Data is aggregated from on-device face detection, audio '
  name: Trillboards Venue Intelligence API
  slug: trillboards-com-venue-intelligence-api
- baseURL: https://api.trillboards.com/v1/advertiser/proof
  baseurl_source: declared
  description: Verify proof signatures
  name: Trillboards Verification API
  slug: trillboards-com-verification-api
- baseURL: https://api.trillboards.com/v1/partner
  baseurl_source: declared
  description: Webhook subscriptions for real-time event notifications
  name: Trillboards Webhooks API
  slug: trillboards-com-webhooks-api
artifact_total: 66
asyncapis:
- description: ''
  name: Trillboards Com Webhooks
  slug: trillboards-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/trillboards-com/capabilities/trillboards-com-capability-edges.yml
  title: Trillboards Business Capability Map
  type: CapabilityMap
  url: capabilities/trillboards-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trillboards-com/agentic-access/trillboards-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trillboards-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trillboards-com/plans/trillboards-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trillboards-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trillboards-com/rules/trillboards-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trillboards-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trillboards-com/json-ld/trillboards-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trillboards-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trillboards-com/vocabulary/trillboards-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trillboards-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trillboards-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trillboards-com/asyncapi/trillboards-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trillboards-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trillboards-com/data-model/trillboards-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trillboards-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/trillboards-com/cli/trillboards-com-cli.yml
  title: ''
  type: CLI
  url: cli/trillboards-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/trillboards-com/changelog/trillboards-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trillboards-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/trillboards-com/conventions/trillboards-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trillboards-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/trillboards-com/conventions/trillboards-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trillboards-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trillboards-com/security/trillboards-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trillboards-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trillboards-com/authentication/trillboards-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trillboards-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/trillboards-com/errors/trillboards-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trillboards-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trillboards-com/conformance/trillboards-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trillboards-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trillboards-com/llms/trillboards-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trillboards-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trillboards-com/mcp/trillboards-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trillboards-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trillboards-com/well-known/trillboards-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trillboards-com-security.txt
- group: auth
  href: https://artifacts.apis.io/trillboards-com/well-known/trillboards-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trillboards-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/trillboards-com/well-known/trillboards-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trillboards-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trillboards-com/hosts/trillboards-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trillboards-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trillboards.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://trillboards.com/support/team/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trillboards.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://trillboards.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://trillboards.com/press/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://trillboards.com/support/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://trillboards.com/support/developers/releases/
- group: company
  title: ''
  type: Blog
  url: https://trillboards.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.trillboards.com/docs/guides/quickstart/partner
- group: docs
  title: ''
  type: Documentation
  url: https://developers.trillboards.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.trillboards.com/docs
- group: auth
  href: https://artifacts.apis.io/trillboards-com/security/trillboards-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trillboards-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trillboards-com/security/trillboards-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trillboards-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trillboards.com/
created: '2026-11-26'
description: Trillboards provides a curated digital‑out‑of‑home (DOOH) audience platform that aggregates measurement, research, and advertising data across US markets. Brands can browse audiences, view performance metrics, and transact to reach consumers via screens, mobile, web, and CTV. The service offers audience insights, reporting tools, and a developer portal for integration.
image: https://api.trillboards.com/api/og/page/home
jsonld:
- class_count: 102
  name: Trillboards Com Context
  property_count: 481
  slug: trillboards-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.trillboards.com requiring an API key.
  name: Trillboards MCP Server
  slug: trillboards-com-mcp-yml
modified: '2026-11-26'
name: Trillboards
nav: Providers
network: true
overview: 'Trillboards publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Ads API, Agent Registration API, AI Discovery API, and 49 more. Tagged areas include Digital Out Of Home, Advertising, Audience Data, Marketing, and Platform.


  The Trillboards catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Trillboards'' developer surface includes CLI, changelog, authentication, support, pricing, engineering blog, getting-started guide, and 30 more developer resources.'
plans:
- name: Trillboards Plans Pricing
  plan_count: 7
  slug: trillboards-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Trillboards API Rules
  rule_count: 59
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 10
  slug: trillboards-com-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 57.6
    discoverability: 91.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 52
    mcp: first-party
    skills: derived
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
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Trillboards Authentication
  slug: trillboards-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Trillboards Domain Security
  slug: trillboards-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trillboards Vulnerability Disclosure
  slug: trillboards-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: trillboards-com-billing-setup
  slug: trillboards-com-billing-setup
  url: https://artifacts.apis.io/trillboards-com/skills/trillboards-com-billing-setup.md
- name: trillboards-com-manage-webhooks
  slug: trillboards-com-manage-webhooks
  url: https://artifacts.apis.io/trillboards-com/skills/trillboards-com-manage-webhooks.md
- name: trillboards-com-omsdk-session-flow
  slug: trillboards-com-omsdk-session-flow
  url: https://artifacts.apis.io/trillboards-com/skills/trillboards-com-omsdk-session-flow.md
- name: trillboards-com-register-partner
  slug: trillboards-com-register-partner
  url: https://artifacts.apis.io/trillboards-com/skills/trillboards-com-register-partner.md
- name: trillboards-com-stripe-connect-onboard
  slug: trillboards-com-stripe-connect-onboard
  url: https://artifacts.apis.io/trillboards-com/skills/trillboards-com-stripe-connect-onboard.md
slug: trillboards-com
tags:
- Digital Out Of Home
- Advertising
- Audience Data
- Marketing
- Platform
website: https://trillboards.com/
---
