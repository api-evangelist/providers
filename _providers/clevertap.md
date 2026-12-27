---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: CleverTap Agentic Access
  operation_count: 11
  slug: clevertap-agentic-access
  summary_line: 11 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Upload, retrieve, update, and delete user profiles in CleverTap with identity, demographic, and custom property data.
  name: CleverTap Profile API
  slug: profile-api
- description: Record user events with arbitrary properties for behavioral segmentation, funnels, and triggered messaging.
  name: CleverTap Event API
  slug: event-api
- description: Programmatically create and manage push, email, SMS, web, and in-app campaigns and retrieve message status reports.
  name: CleverTap Campaign API
  slug: campaign-api
- description: Raise a Bulletin in CleverTap when a business event is triggered, used to drive real-time campaign delivery from external systems.
  name: CleverTap Bulletins API
  slug: bulletins-api
- description: Manage product catalog data feeding personalization, recommendations, and product-aware messaging.
  name: CleverTap Catalog API
  slug: catalog-api
- description: Create and update custom lists used as audience segments in campaigns and journeys.
  name: CleverTap Custom List API
  slug: custom-list-api
- description: Manage feature flags and remote configuration variables delivered to mobile apps and websites.
  name: CleverTap Remote Config API
  slug: remote-config-api
- description: Query real-time counts and trends of events, profiles, and segments.
  name: CleverTap Real-Time Counts API
  slug: counts-api
- baseURL: https://api.clevertap.com
  baseurl_source: declared
  description: The Campaigns API from CleverTap — 3 operation(s) for campaigns.
  name: CleverTap Campaigns API
  phrasing_intents:
  - id: createCampaign
    intent: Create a campaign
    question: How do I send a push or email campaign to a segment?
  - id: stopCampaign
    intent: Stop a campaign
    question: How do I stop a campaign that is still running?
  - id: getCampaignResult
    intent: Get a campaign's result report
    question: How do I see the result of a campaign I sent?
  phrasing_ops: 3
  slug: clevertap-campaigns-api
- baseURL: https://api.clevertap.com
  baseurl_source: declared
  description: The Events API from CleverTap — 2 operation(s) for events.
  name: CleverTap Events API
  phrasing_intents:
  - id: upload
    intent: Upload user profiles or events
    question: How do I send user profiles and events to CleverTap?
  - id: queryEvents
    intent: Query events
    question: Can I query the events stored in CleverTap?
  phrasing_ops: 2
  slug: clevertap-events-api
- baseURL: https://api.clevertap.com
  baseurl_source: declared
  description: The Profiles API from CleverTap — 4 operation(s) for profiles.
  name: CleverTap Profiles API
  phrasing_intents:
  - id: upload
    intent: Upload user profiles or events
    question: How do I send a batch of user profiles or events to CleverTap?
  - id: getProfile
    intent: Get a user profile
    question: How do I look up a single user's profile by identity?
  - id: queryProfiles
    intent: Search or query user profiles
    question: How do I find users matching a search query?
  - id: disassociateProfile
    intent: Delete user profiles
    question: How do I delete a user's profile from CleverTap?
  phrasing_ops: 4
  slug: clevertap-profiles-api
- baseURL: https://api.clevertap.com
  baseurl_source: declared
  description: The Reports API from CleverTap — 2 operation(s) for reports.
  name: CleverTap Reports API
  phrasing_intents:
  - id: getEventCounts
    intent: Count events across the account
    question: How many events has my account recorded?
  - id: getProfileCounts
    intent: Count profiles across the account
    question: How many profiles exist in my account?
  phrasing_ops: 2
  slug: clevertap-reports-api
artifact_total: 33
asyncapis:
- description: ''
  name: Clevertap Webhooks
  slug: clevertap-webhooks
collections:
- collection_type: open
  name: CleverTap REST Campaigns API
  slug: open-clevertap-campaigns-api
- collection_type: open
  name: CleverTap REST Campaigns Events API
  slug: open-clevertap-events-api
- collection_type: open
  name: CleverTap REST Campaigns Profiles API
  slug: open-clevertap-profiles-api
- collection_type: open
  name: CleverTap REST Campaigns Reports API
  slug: open-clevertap-reports-api
- collection_type: open
  name: CleverTap REST API
  slug: open-clevertap
common:
- group: other
  href: https://artifacts.apis.io/clevertap/capabilities/clevertap-capability-edges.yml
  title: CleverTap Business Capability Map
  type: CapabilityMap
  url: capabilities/clevertap-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clevertap/agentic-access/clevertap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clevertap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clevertap/security/clevertap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clevertap-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clevertap/security/clevertap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clevertap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clevertap/authentication/clevertap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clevertap-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CleverTap
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clevertap
- group: company
  title: ''
  type: Website
  url: https://clevertap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.clevertap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.clevertap.com/docs
- group: auth
  title: ''
  type: Authentication
  url: https://developer.clevertap.com/docs/api-authentication
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clevertap.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://clevertap.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clevertap.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clevertap.com/terms-of-service/
- group: design
  href: https://artifacts.apis.io/clevertap/json-ld/clevertap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clevertap-context.jsonld
- group: design
  href: https://artifacts.apis.io/clevertap/rules/clevertap-rules.yml
  title: ''
  type: Spectral
  url: rules/clevertap-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.clevertap.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://clevertap.com/blog
- group: build
  href: https://artifacts.apis.io/clevertap/packages/clevertap-packages.yml
  title: ''
  type: Packages
  url: packages/clevertap-packages.yml
- group: build
  href: https://artifacts.apis.io/clevertap/packages/clevertap-packages.yml
  title: ''
  type: SDKs
  url: packages/clevertap-packages.yml
- group: agent
  href: https://artifacts.apis.io/clevertap/well-known/clevertap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clevertap-well-known.yml
- group: agent
  href: https://artifacts.apis.io/clevertap/mcp/clevertap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clevertap-mcp.yml
- group: build
  href: https://artifacts.apis.io/clevertap/mcp/clevertap-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clevertap-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clevertap/llms/clevertap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clevertap-llms.txt
- group: auth
  href: https://artifacts.apis.io/clevertap/scopes/clevertap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clevertap-scopes.yml
- group: design
  href: https://artifacts.apis.io/clevertap/conventions/clevertap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clevertap-conventions.yml
- group: design
  href: https://artifacts.apis.io/clevertap/errors/clevertap-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clevertap-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clevertap/lifecycle/clevertap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clevertap-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/clevertap/changelog/clevertap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clevertap-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.clevertap.com/docs/changelog
- group: design
  href: https://artifacts.apis.io/clevertap/conformance/clevertap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clevertap-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://clevertap.com/security/
- group: design
  href: https://artifacts.apis.io/clevertap/asyncapi/clevertap-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clevertap-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clevertap/data-model/clevertap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clevertap-data-model.yml
- group: agent
  href: https://artifacts.apis.io/clevertap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/clevertap/overlays/clevertap-profiles-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clevertap-profiles-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clevertap/overlays/clevertap-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clevertap-events-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clevertap/overlays/clevertap-campaigns-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clevertap-campaigns-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clevertap/overlays/clevertap-reports-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clevertap-reports-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/clevertap/plans/clevertap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clevertap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clevertap/rate-limits/clevertap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clevertap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clevertap/finops/clevertap-finops.yml
  title: ''
  type: FinOps
  url: finops/clevertap-finops.yml
- group: build
  title: ''
  type: Postman
  url: https://developer.clevertap.com/docs/clevertap-postman-collection
- group: docs
  title: ''
  type: APIReference
  url: https://developer.clevertap.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.clevertap.com/docs/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://developer.clevertap.com/docs/api-quickstart-guide
- group: operate
  title: ''
  type: Support
  url: https://help.clevertap.com/
- group: start
  title: ''
  type: SignUp
  url: https://eu1.dashboard.clevertap.com/self-serve.html
- group: start
  title: ''
  type: Login
  url: https://eu1.dashboard.clevertap.com/
- group: other
  href: https://artifacts.apis.io/clevertap/privacy/clevertap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clevertap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clevertap/compliance/clevertap-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clevertap-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clevertap/clevertap-cordova
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clevertap/clevertap-expo-plugin
created: '2024-11-14'
description: CleverTap is a customer engagement and retention platform that helps businesses understand user behavior, segment audiences, and deliver personalized experiences across mobile push, email, SMS, in-app, web push, and WhatsApp channels. CleverTap exposes a comprehensive REST API surface covering profiles, events, campaigns, real-time analytics, catalogs, feature flags, and more, authenticated via account ID and passcode headers.
finops:
- has_sources: true
  method: derived
  name: CleverTap Finops
  primary_unit: up to 5,000 mau (selectable mau tiers)
  service_category: ''
  slug: clevertap-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clevertap.png
jsonld:
- class_count: 0
  name: Clevertap Context
  property_count: 6
  slug: clevertap-context
layout: provider
mcp_servers:
- description: CleverTap operates a first-party remote MCP server at mcp.clevertap.com. The server is OAuth-protected end to end, so tools/list and initialize both return 401 anonymously and the live tool schemas ca
  name: CleverTap MCP Server
  slug: clevertap
modified: '2026-08-13'
name: CleverTap
nav: Providers
network: true
overview: 'CleverTap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Campaigns API, Events API, Profiles API, and 9 more. Tagged areas include Audiences, Customer Engagement, Customer Retention, Marketing Automation, and Mobile Engagement.


  The CleverTap catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CleverTap''s developer surface includes authentication, documentation, pricing, engineering blog, changelog, API reference, getting-started guide, and 47 more developer resources.'
plans:
- name: CleverTap Plans Pricing
  plan_count: 3
  slug: clevertap-plans-pricing
- name: CleverTap Price Estimates
  plan_count: 0
  slug: clevertap-price-estimates
random_paper: 6
rate_limits:
- limit_count: 23
  name: CleverTap Rate Limits
  slug: clevertap-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: CleverTap API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: clevertap-rules
scopes:
- name: CleverTap Scopes
  scope_count: 4
  slug: clevertap-scopes
  summary_line: 4 scopes · authorizationCode/refreshToken
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.76
  coverage:
    artifact_dirs: 37
    catalog_earned: 72.8
    catalog_earned_first_party: 24.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 29.5
    contract_quality: 58.5
    developer_ergonomics: 47.1
    discoverability: 75.0
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clevertap/clevertap-2026-06-20T174517.png
security:
- kind: authentication
  name: CleverTap Authentication
  slug: clevertap-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: CleverTap Domain Security
  slug: clevertap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CleverTap Trust Center
  slug: clevertap-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, HIPAA, GDPR, CSA STAR
skill_count: 3
skills:
- name: Create a CleverTap campaign and report on it
  slug: clevertap-create-and-report-on-a-campaign
  url: https://artifacts.apis.io/clevertap/skills/clevertap-create-and-report-on-a-campaign.md
- name: Ingest CleverTap profiles and events
  slug: clevertap-ingest-profiles-and-events
  url: https://artifacts.apis.io/clevertap/skills/clevertap-ingest-profiles-and-events.md
- name: Query CleverTap profiles, events and counts
  slug: clevertap-query-profiles-events-and-counts
  url: https://artifacts.apis.io/clevertap/skills/clevertap-query-profiles-events-and-counts.md
slug: clevertap
tags:
- Audiences
- Customer Engagement
- Customer Retention
- Marketing Automation
- Mobile Engagement
- Push Notifications
- User Behavior
website: https://clevertap.com/
---
