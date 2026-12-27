---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 48.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted Model Context Protocol endpoint served from the Playable web property and advertised through RFC 9728 protected-resource metadata at playable.com/.well-known/oauth-protected-resource. Requires '
  name: Playable MCP Server
  slug: playable-mcp-server
- description: Browser-side JavaScript SDK (`@playable-marketing/campaign-sdk`) that exposes a promise-based `window.sdk` object plus an event stream so a host page can listen to campaign events and read campaign co
  name: Playable Campaign SDK
  slug: playable-campaign-sdk
- baseURL: https://api.playable.com
  baseurl_source: declared
  description: Campaigns
  name: Playable Campaigns API
  phrasing_intents:
  - id: getV1CampaignTypes
    intent: List campaign types
    question: What types of campaigns are available, like luck or skill?
  - id: getV1CampaignTypeByCampaignType
    intent: Get a campaign type
    question: What does a particular campaign type include?
  - id: getV1Campaigns
    intent: List campaigns
    question: Which campaigns are set up in my account?
  - id: getV1CampaignByCampaign
    intent: Get a campaign
    question: What are the details of one campaign?
  - id: postV1CampaignByCampaign
    intent: Update a campaign
    question: How do I rename a campaign or change its active dates?
  - id: deleteV1CampaignByCampaign
    intent: Delete a campaign
    question: Can I delete a campaign I no longer run?
  - id: postV1CampaignByCampaignActivate
    intent: Activate a campaign
    question: How do I turn a campaign on for a set period?
  - id: postV1CampaignByCampaignPause
    intent: Pause a campaign
    question: Can I temporarily stop a campaign without deleting it?
  phrasing_ops: 38
  slug: playable-campaigns-api
- baseURL: https://api.playable.com
  baseurl_source: declared
  description: The media API from Playable — 1 operation(s) for media.
  name: Playable Media API
  phrasing_intents:
  - id: postV1MediaUpload
    intent: Upload a media file
    question: How do I upload an audio or video file to the media library?
  phrasing_ops: 1
  slug: playable-media-api
- baseURL: https://api.playable.com
  baseurl_source: declared
  description: The user API from Playable — 1 operation(s) for user.
  name: Playable User API
  phrasing_intents:
  - id: postV1UserCreateLoginToken
    intent: Create a single-use login token
    question: How do I generate a one-time token for a user to sign into the platform?
  phrasing_ops: 1
  slug: playable-user-api
- baseURL: https://api.playable.com
  baseurl_source: declared
  description: OAuth
  name: Playable OAUTH API
  phrasing_intents:
  - id: postOauthToken
    intent: Get an access token for the API
    question: How do I get an access token to call the Playable API?
  phrasing_ops: 1
  slug: playable-oauth-api
artifact_total: 21
asyncapis:
- description: ''
  name: Playable Webhooks
  slug: playable-webhooks
collections:
- collection_type: open
  name: Swagger with Laravel
  slug: open-playable-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://playable.com/learn/blog/feed/
- group: other
  href: https://artifacts.apis.io/playable/capabilities/playable-capability-edges.yml
  title: Playable Business Capability Map
  type: CapabilityMap
  url: capabilities/playable-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/playable/security/playable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playable.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.playable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.playable.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://api.playable.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.playable.com/en/articles/10384051-developer
- group: operate
  title: ''
  type: Support
  url: https://playable.com/help-center/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.playable.com/en/
- group: company
  title: ''
  type: Blog
  url: https://playable.com/learn/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://playable.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://playable.com/demo/
- group: start
  title: ''
  type: Login
  url: https://app.playable.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playable.com/terms-and-conditions-v2/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playable.com/privacy-policy-for-playable-aps/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.playable.com/
- group: auth
  title: ''
  type: Compliance
  url: https://playable.com/iso-gdpr-security/
- group: auth
  href: https://artifacts.apis.io/playable/security/playable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/playable-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/playable/plans/playable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/playable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/playable/rate-limits/playable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/playable-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/playable/authentication/playable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/playable-authentication.yml
- group: auth
  href: https://artifacts.apis.io/playable/scopes/playable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/playable-scopes.yml
- group: design
  href: https://artifacts.apis.io/playable/conventions/playable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/playable-conventions.yml
- group: design
  href: https://artifacts.apis.io/playable/lifecycle/playable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/playable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/playable/conformance/playable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/playable-conformance.yml
- group: design
  href: https://artifacts.apis.io/playable/errors/playable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/playable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/playable/errors/playable-integration-status-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/playable-integration-status-codes.yml
- group: start
  href: https://artifacts.apis.io/playable/sandbox/playable-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/playable-sandbox.yml
- group: design
  href: https://artifacts.apis.io/playable/data-model/playable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/playable-data-model.yml
- group: build
  href: https://artifacts.apis.io/playable/packages/playable-packages.yml
  title: ''
  type: Packages
  url: packages/playable-packages.yml
- group: build
  href: https://artifacts.apis.io/playable/packages/playable-packages.yml
  title: ''
  type: SDKs
  url: packages/playable-packages.yml
- group: design
  href: https://artifacts.apis.io/playable/components/playable-components.yml
  title: ''
  type: Components
  url: components/playable-components.yml
- group: design
  href: https://artifacts.apis.io/playable/asyncapi/playable-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/playable-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/playable/mcp/playable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/playable-mcp.yml
- group: agent
  href: https://artifacts.apis.io/playable/well-known/playable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/playable-well-known.yml
- group: agent
  href: https://artifacts.apis.io/playable/llms/playable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playable-llms.txt
- group: agent
  href: https://artifacts.apis.io/playable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/playable/overlays/playable-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/playable-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/playable/terms/playable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/playable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/playable/privacy/playable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/playable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/playable/compliance/playable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/playable-compliance.yml
- group: other
  href: https://artifacts.apis.io/playable/eligibility/playable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/playable-eligibility.yml
created: '2026-08-12'
description: Playable (formerly Leadfamly, Playable ApS, Aarhus Denmark and London UK) is a self-service marketing gamification platform used by brands to build, publish and measure interactive campaigns — spin-the-wheel, advent calendars, quizzes, scratch cards, memory and skill games — across web, email, in-app, in-store and retail-media placements. The platform pairs a campaign builder with zero-party data collection, prize and voucher management, ESP/CRM/storage integrations, webhooks and campaign analytics. Programmatic access is delivered through a public REST API at api.playable.com documented with an OpenAPI 3.0 definition and secured with OAuth 2.0 client-credentials scoped per capability, plus a browser-side campaign SDK published to npm. API access is a Premium-plan entitlement; developer apps and credentials are created under Global settings.
finops:
- has_sources: true
  method: derived
  name: Playable Finops
  primary_unit: ''
  service_category: ''
  slug: playable-finops
  template: true
image: https://playable.com/wp-content/uploads/2022/09/Logo_Playable_wobble.png
layout: provider
mcp_servers:
- description: Remote MCP server at playable.com over HTTP.
  name: Playable MCP Server
  slug: playable
modified: '2026-10-06'
name: Playable
nav: Providers
network: true
overview: 'Playable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Campaigns API, Media API, User API, and 3 more. Tagged areas include Company, Marketing Gamification, Interactive Marketing, Campaign Management, and Zero-Party Data.


  The Playable catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Playable''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Playable Plans Pricing
  plan_count: 3
  slug: playable-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Playable Rate Limits
  slug: playable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Playable API Rules
  rule_count: 53
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 8
  slug: playable-rules
scopes:
- name: Playable Scopes
  scope_count: 37
  slug: playable-scopes
  summary_line: 37 scopes · clientCredentials
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.5
  coverage:
    artifact_dirs: 39
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 61.3
    developer_ergonomics: 71.5
    discoverability: 68.3
    operational_transparency: 40.5
  previous_composite: 62.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/playable/playable-2026-08-17T080409.png
security:
- kind: authentication
  name: Playable Authentication
  slug: playable-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Playable Domain Security
  slug: playable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Playable Trust Center
  slug: playable-trust-center
  summary_line: ISO 27001:2022, ISAE 3000 Type 2, GDPR
skill_count: 4
skills:
- name: Award prizes and notify Playable winners
  slug: playable-award-and-notify-winners
  url: https://artifacts.apis.io/playable/skills/playable-award-and-notify-winners.md
- name: Run a Playable campaign lifecycle
  slug: playable-manage-campaign-lifecycle
  url: https://artifacts.apis.io/playable/skills/playable-manage-campaign-lifecycle.md
- name: Pull player registrations from a Playable campaign
  slug: playable-pull-campaign-registrations
  url: https://artifacts.apis.io/playable/skills/playable-pull-campaign-registrations.md
- name: Report on Playable campaign performance
  slug: playable-report-campaign-performance
  url: https://artifacts.apis.io/playable/skills/playable-report-campaign-performance.md
slug: playable
tags:
- Company
- Marketing Gamification
- Interactive Marketing
- Campaign Management
- Zero-Party Data
- Lead Generation
- Loyalty
- MarTech
- Webhook
- OAuth
- Authentication
website: https://playable.com/
---
