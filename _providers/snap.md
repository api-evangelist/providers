---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'OAuth 2.0 REST API for managing Snapchat advertising: organizations, ad accounts, campaigns, ad squads, ads, creatives, media, audience segments, measurement/reporting, the Conversions API (server-to-'
  name: Snapchat Marketing API
  slug: snapchat-marketing-api
- description: Snap's first-party hosted Model Context Protocol server, letting supported agents read the caller's authorized Snapchat Ads data over streamable HTTP. Read-only in this release; write access is docume
  name: Snapchat Ads MCP
  slug: snapchat-ads-mcp
- description: OAuth 2.0 and OpenID Connect identity platform for "Login with Snapchat", plus Creative Kit and Bitmoji Kit. Lets third-party apps authenticate Snapchatters, fetch approved profile fields, and share c
  name: Snap Kit / Login Kit
  slug: snap-kit-login-kit
- description: SDK and API for embedding Snap's augmented-reality Lenses (Lens Studio content) into third-party mobile and web apps, including a push-to-device API for managing Lens groups and experiences.
  name: Camera Kit
  slug: camera-kit
- baseURL: https://adsapi.snapchat.com/v1
  baseurl_source: declared
  description: The Conversion API from Snap — 4 operation(s) for conversion.
  name: Snap Conversion API
  phrasing_intents:
  - id: sendData
    intent: Send conversion data
    question: How do I send a conversion from my site to Snap?
  - id: sendTestData
    intent: Send test conversion data
    question: Can I send test conversion data before going live?
  - id: conversionValidateLogs
    intent: List recent test conversion events
    question: What test conversion events were sent in the last 24 hours?
  - id: conversionValidateStats
    intent: Get test and live conversion stats
    question: How many test and live conversions did an asset get in the last hour?
  phrasing_ops: 4
  slug: snap-conversion-api
- baseURL: https://adsapi.snapchat.com/v1
  baseurl_source: declared
  description: The Events API from Snap — 4 operation(s) for events.
  name: Snap Events API
  phrasing_intents:
  - id: sendEvent
    intent: Send a conversion event
    question: How do I send a Snap conversion event for an asset?
  - id: sendValidationEvent
    intent: Validate a conversion event
    question: How do I validate a conversion event before sending it?
  - id: getValidationLogs
    intent: Get conversion event validation logs
    question: What validation errors have been logged for an asset's events?
  - id: getValidationStats
    intent: Get conversion event validation stats
    question: What percentage of an asset's events pass validation?
  phrasing_ops: 4
  slug: snap-events-api
artifact_total: 20
asyncapis:
- description: ''
  name: Snap Lead Gen Webhooks
  slug: snap-lead-gen-webhooks
common:
- group: other
  href: https://artifacts.apis.io/snap/capabilities/snap-capability-edges.yml
  title: Snap Business Capability Map
  type: CapabilityMap
  url: capabilities/snap-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.snap.com/
- group: agent
  href: https://artifacts.apis.io/snap/skills/snap-send-conversion-events.md
  title: ''
  type: AgentSkill
  url: skills/snap-send-conversion-events.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.snap.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.snap.com/api/marketing-api/Ads-API/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.snap.com/api/marketing-api/Ads-API/api-patterns
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.snap.com/api/marketing-api/Ads-API/quick-start
- group: auth
  href: https://artifacts.apis.io/snap/authentication/snap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/snap/scopes/snap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/snap-scopes.yml
- group: build
  href: https://artifacts.apis.io/snap/packages/snap-packages.yml
  title: ''
  type: SDKs
  url: packages/snap-packages.yml
- group: build
  href: https://artifacts.apis.io/snap/packages/snap-packages.yml
  title: ''
  type: Packages
  url: packages/snap-packages.yml
- group: design
  href: https://artifacts.apis.io/snap/conventions/snap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/snap-conventions.yml
- group: design
  href: https://artifacts.apis.io/snap/errors/snap-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/snap-error-codes.yml
- group: design
  href: https://artifacts.apis.io/snap/lifecycle/snap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/snap-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/snap/lifecycle/snap-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/snap-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/snap/changelog/snap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/snap-changelog.yml
- group: design
  href: https://artifacts.apis.io/snap/conformance/snap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snap/mcp/snap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/snap-mcp.yml
- group: build
  href: https://artifacts.apis.io/snap/mcp/snap-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/snap-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/snap/openapi/_original/snap-conversions-api-v3-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/snap-conversions-api-v3-openapi.yml
- group: docs
  href: https://artifacts.apis.io/snap/openapi/_original/snap-conversions-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/snap-conversions-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/snap/overlays/snap-conversions-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/snap-conversions-api-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/snap/overlays/snap-conversions-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/snap-conversions-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/snap/asyncapi/snap-lead-gen-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/snap-lead-gen-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/snap/rate-limits/snap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/snap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/snap/plans/snap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snap-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/snap/sandbox/snap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/snap-sandbox.yml
- group: design
  href: https://artifacts.apis.io/snap/components/snap-components.yml
  title: ''
  type: Components
  url: components/snap-components.yml
- group: auth
  href: https://artifacts.apis.io/snap/security/snap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/snap-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/snap/llms/snap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snap-llms.txt
- group: agent
  href: https://artifacts.apis.io/snap/well-known/snap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snap-well-known.yml
- group: auth
  href: https://artifacts.apis.io/snap/security/snap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/snap/security/snap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snap/security/snap-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/snap-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/snap/data-model/snap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snap-data-model.yml
- group: agent
  href: https://artifacts.apis.io/snap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Snapchat
- group: company
  title: ''
  type: Blog
  url: https://eng.snap.com/
- group: operate
  title: ''
  type: Support
  url: https://businesshelp.snapchat.com
- group: start
  title: ''
  type: SignUp
  url: https://ads.snapchat.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snap.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snap.com/privacy/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/snap/terms/snap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snap/privacy/snap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snap/eligibility/snap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/snap/ai-preferences/snap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/snap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/snap/data-license/snap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/snap-data-license.yml
created: '2026-07-17'
description: 'Snap Inc. is the technology company behind Snapchat, Bitmoji, Spectacles, and Lens Studio. Its Snap for Developers program exposes several public APIs and SDKs: the Snapchat Marketing API (Ads API, Ads Gallery API, Conversions API, and Public Profile API) for programmatically managing organizations, ad accounts, campaigns, ad squads, ads, creatives, audiences, measurement, and server-to-server conversion events; Snap Kit / Login Kit for OAuth 2.0 and OpenID Connect powered "Login with Snapchat", Creative Kit, and Bitmoji Kit; and Camera Kit for embedding Snap''s augmented-reality Lenses into third-party apps and web experiences. The Marketing API is an OAuth 2.0 REST API served from adsapi.snapchat.com/v1 with cursor pagination and a structured request envelope. Snap publishes first-party OpenAPI 3.0 for the Conversions API in its own Business SDK repositories, ships a hosted read-only MCP server for Snapchat Ads at mcp.snapchat.com/ads with pre-registered OAuth clients for
  five agents, and delivers lead-generation leads by HMAC-signed webhook. First-party SDKs are published for Java, Python, PHP, Ruby, Go, JavaScript (Camera Kit on npm), Android, and iOS. Snap was surfaced as a portfolio company of General Catalyst and enriched into the API Evangelist network.'
finops:
- has_sources: true
  method: derived
  name: Snap Finops
  primary_unit: ''
  service_category: ''
  slug: snap-finops
  template: true
image: https://developers.snap.com/img/snap-developer-logo.png
layout: provider
mcp_servers:
- description: Snap publishes a first-party hosted MCP server, "Snapchat Ads MCP", that lets supported agents read the caller's authorized Snapchat Ads data through the Ads API. The release is READ-ONLY — an agent c
  name: Snap MCP Server
  slug: snap-ads
modified: '2026-09-16'
name: Snap
nav: Providers
network: true
overview: 'Snap publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Conversion API, Events API, and 4 more. Tagged areas include Company, Advertising, Marketing, Social Media, and Augmented Reality.


  The Snap catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Snap''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, engineering blog, and 40 more developer resources.'
plans:
- name: Snap Plans Pricing
  plan_count: 0
  slug: snap-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Snap Rate Limits
  slug: snap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Snap API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 1
  slug: snap-rules
scopes:
- name: Snap Scopes
  scope_count: 4
  slug: snap-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.93
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 51.2
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snap/snap-2026-08-17T081939.png
security:
- kind: authentication
  name: Snap Authentication
  slug: snap-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Snap Domain Security
  slug: snap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Snap Vulnerability Disclosure
  slug: snap-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Snap Trust Center
  slug: snap-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: snap-launch-ad
  slug: snap-launch-ad
  url: https://artifacts.apis.io/snap/skills/snap-launch-ad.md
- name: snap-receive-lead-webhooks
  slug: snap-receive-lead-webhooks
  url: https://artifacts.apis.io/snap/skills/snap-receive-lead-webhooks.md
- name: snap-send-conversion-events
  slug: snap-send-conversion-events
  url: https://artifacts.apis.io/snap/skills/snap-send-conversion-events.md
slug: snap
tags:
- Company
- Advertising
- Marketing
- Social Media
- Augmented Reality
- Camera
- Authentication
- Identity
- Conversion
- Attribution
- SDK
website: https://www.snap.com/
---
