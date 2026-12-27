---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: mostly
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 2
  name: FnlOwl Agentic Access
  operation_count: 133
  slug: fnlowl-com-agentic-access
  summary_line: 133 operations · 82 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The advisor API from FnlOwl — 3 operation(s) for advisor.
  name: FnlOwl Advisor API
  slug: fnlowl-com-advisor-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The analytics API from FnlOwl — 4 operation(s) for analytics.
  name: FnlOwl Analytics API
  slug: fnlowl-com-analytics-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The billing API from FnlOwl — 5 operation(s) for billing.
  name: FnlOwl Billing API
  slug: fnlowl-com-billing-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The campaigns API from FnlOwl — 3 operation(s) for campaigns.
  name: FnlOwl Campaigns API
  slug: fnlowl-com-campaigns-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The capture API from FnlOwl — 8 operation(s) for capture.
  name: FnlOwl Capture API
  slug: fnlowl-com-capture-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The chat API from FnlOwl — 1 operation(s) for chat.
  name: FnlOwl Chat API
  slug: fnlowl-com-chat-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The developer API from FnlOwl — 4 operation(s) for developer.
  name: FnlOwl Developer API
  slug: fnlowl-com-developer-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The email API from FnlOwl — 7 operation(s) for email.
  name: FnlOwl Email API
  slug: fnlowl-com-email-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The identity API from FnlOwl — 4 operation(s) for identity.
  name: FnlOwl Identity API
  slug: fnlowl-com-identity-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The integrations API from FnlOwl — 23 operation(s) for integrations.
  name: FnlOwl Integrations API
  slug: fnlowl-com-integrations-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The leads API from FnlOwl — 5 operation(s) for leads.
  name: FnlOwl Leads API
  slug: fnlowl-com-leads-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The oauth API from FnlOwl — 4 operation(s) for oauth.
  name: FnlOwl OAuth API
  slug: fnlowl-com-oauth-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The sequences API from FnlOwl — 5 operation(s) for sequences.
  name: FnlOwl Sequences API
  slug: fnlowl-com-sequences-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The settings API from FnlOwl — 14 operation(s) for settings.
  name: FnlOwl Settings API
  slug: fnlowl-com-settings-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The signin API from FnlOwl — 6 operation(s) for signin.
  name: FnlOwl Signin API
  slug: fnlowl-com-signin-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The transactional API from FnlOwl — 3 operation(s) for transactional.
  name: FnlOwl Transactional API
  slug: fnlowl-com-transactional-api
- baseURL: https://api.fnlowl.com
  baseurl_source: declared
  description: The widgets API from FnlOwl — 6 operation(s) for widgets.
  name: FnlOwl Widgets API
  slug: fnlowl-com-widgets-api
artifact_total: 78
asyncapis:
- description: ''
  name: Fnlowl Com Webhooks
  slug: fnlowl-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fnlowl-com/capabilities/fnlowl-com-capability-edges.yml
  title: FnlOwl Business Capability Map
  type: CapabilityMap
  url: capabilities/fnlowl-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fnlowl-com/agentic-access/fnlowl-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fnlowl-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fnlowl-com/plans/fnlowl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fnlowl-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fnlowl-com/rules/fnlowl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fnlowl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fnlowl-com/json-ld/fnlowl-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fnlowl-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fnlowl-com/vocabulary/fnlowl-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fnlowl-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fnlowl-com/asyncapi/fnlowl-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fnlowl-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fnlowl-com/data-model/fnlowl-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fnlowl-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fnlowl-com/authentication/fnlowl-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fnlowl-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fnlowl-com/errors/fnlowl-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fnlowl-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fnlowl-com/conformance/fnlowl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fnlowl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fnlowl-com/well-known/fnlowl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fnlowl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fnlowl-com/hosts/fnlowl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fnlowl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fnlowl-com/vendors/fnlowl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fnlowl-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/fnlowl-com/packages/fnlowl-com-packages.yml
  title: ''
  type: SDKs
  url: packages/fnlowl-com-packages.yml
- group: build
  href: https://artifacts.apis.io/fnlowl-com/packages/fnlowl-com-packages.yml
  title: ''
  type: Packages
  url: packages/fnlowl-com-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://fnlowl.com/articles/sign-up-for-email-list-wordpress-list-building/
- group: docs
  title: ''
  type: APIReference
  url: https://fnlowl.com/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://fnlowl.com/docs/get-started/quickstart
- group: auth
  href: https://artifacts.apis.io/fnlowl-com/security/fnlowl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fnlowl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fnlowl.com/
created: '2026-11-08'
description: FnlOwl provides a widget that turns any blog post into an email capture tool, delivering lead magnets and automating follow‑up sequences. It combines lead capture, delivery, and nurturing in a single backend, eliminating the need for separate popup tools and email service providers. Pricing starts at $9 per month for the Stream plan, with higher tiers offering more features.
image: https://fnlowl.com/favicon.png
json_schemas:
- name: AdvisorChat
  property_count: 3
  slug: fnlowl-com-advisor-chat
- name: AdvisorReply
  property_count: 2
  slug: fnlowl-com-advisor-reply
- name: AdvisorSend
  property_count: 2
  slug: fnlowl-com-advisor-send
- name: AdvisorThread
  property_count: 2
  slug: fnlowl-com-advisor-thread
- name: AiConfigPatch
  property_count: 6
  slug: fnlowl-com-ai-config-patch
- name: AiConfig
  property_count: 6
  slug: fnlowl-com-ai-config
- name: AnalyticsOverview
  property_count: 11
  slug: fnlowl-com-analytics-overview
- name: ApiKeyCreated
  property_count: 6
  slug: fnlowl-com-api-key-created
- name: ApiKey
  property_count: 7
  slug: fnlowl-com-api-key
- name: BillingUsage
  property_count: 15
  slug: fnlowl-com-billing-usage
- name: BrandConfigPatch
  property_count: 14
  slug: fnlowl-com-brand-config-patch
- name: BrandConfig
  property_count: 15
  slug: fnlowl-com-brand-config
- name: CampaignDraft
  property_count: 4
  slug: fnlowl-com-campaign-draft
- name: Campaign
  property_count: 8
  slug: fnlowl-com-campaign
- name: ChatReply
  property_count: 1
  slug: fnlowl-com-chat-reply
- name: ChatRequest
  property_count: 1
  slug: fnlowl-com-chat-request
- name: ChoosePlanBody
  property_count: 2
  slug: fnlowl-com-choose-plan-body
- name: ConnectedApp
  property_count: 6
  slug: fnlowl-com-connected-app
- name: IntegrationConnect
  property_count: 2
  slug: fnlowl-com-integration-connect
- name: IntegrationInstall
  property_count: 1
  slug: fnlowl-com-integration-install
- name: Integration
  property_count: 6
  slug: fnlowl-com-integration
- name: LeadImportResult
  property_count: 3
  slug: fnlowl-com-lead-import-result
- name: LeadImport
  property_count: 3
  slug: fnlowl-com-lead-import
- name: LeadPatch
  property_count: 1
  slug: fnlowl-com-lead-patch
- name: Lead
  property_count: 16
  slug: fnlowl-com-lead
- name: OAuthDecisionResult
  property_count: 1
  slug: fnlowl-com-oauth-decision-result
- name: OAuthDecision
  property_count: 3
  slug: fnlowl-com-oauth-decision
- name: OAuthRequest
  property_count: 5
  slug: fnlowl-com-oauth-request
- name: PlanUsage
  property_count: 8
  slug: fnlowl-com-plan-usage
- name: ProjectBody
  property_count: 2
  slug: fnlowl-com-project-body
- name: ProjectBrandOverridePatch
  property_count: 14
  slug: fnlowl-com-project-brand-override-patch
- name: ProjectBrandOverride
  property_count: 14
  slug: fnlowl-com-project-brand-override
- name: ProjectPatchBody
  property_count: 3
  slug: fnlowl-com-project-patch-body
- name: Project
  property_count: 4
  slug: fnlowl-com-project
- name: PublicWidget
  property_count: 47
  slug: fnlowl-com-public-widget
- name: RequestCodeBody
  property_count: 2
  slug: fnlowl-com-request-code-body
- name: SendingDomain
  property_count: 4
  slug: fnlowl-com-sending-domain
- name: SendingStatus
  property_count: 7
  slug: fnlowl-com-sending-status
- name: SentEmail
  property_count: 8
  slug: fnlowl-com-sent-email
- name: SequenceActivationRequest
  property_count: 5
  slug: fnlowl-com-sequence-activation-request
- name: SequenceDraft
  property_count: 5
  slug: fnlowl-com-sequence-draft
- name: Sequence
  property_count: 6
  slug: fnlowl-com-sequence
- name: Session
  property_count: 3
  slug: fnlowl-com-session
- name: ShopifySubscribeBody
  property_count: 2
  slug: fnlowl-com-shopify-subscribe-body
- name: Suppression
  property_count: 3
  slug: fnlowl-com-suppression
- name: TransactionalTemplate
  property_count: 6
  slug: fnlowl-com-transactional-template
- name: VerifyCodeBody
  property_count: 2
  slug: fnlowl-com-verify-code-body
- name: VerifyLinkBody
  property_count: 1
  slug: fnlowl-com-verify-link-body
- name: VerifyPasswordBody
  property_count: 2
  slug: fnlowl-com-verify-password-body
- name: Webhook
  property_count: 7
  slug: fnlowl-com-webhook
- name: WidgetCreate
  property_count: 61
  slug: fnlowl-com-widget-create
- name: WidgetPatch
  property_count: 61
  slug: fnlowl-com-widget-patch
- name: WidgetResults
  property_count: 12
  slug: fnlowl-com-widget-results
- name: Widget
  property_count: 69
  slug: fnlowl-com-widget
jsonld:
- class_count: 80
  name: Fnlowl Com Context
  property_count: 233
  slug: fnlowl-com-context
layout: provider
modified: '2026-11-08'
name: FnlOwl
nav: Providers
network: true
overview: 'FnlOwl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Advisor API, Analytics API, Billing API, and 14 more. Tagged areas include Lead Capture, Email Automation, Software-as-a-Service, Marketing Tools, and Small Business.


  The FnlOwl catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FnlOwl''s developer surface includes authentication, signup flow, API reference, getting-started guide, and 17 more developer resources.'
plans:
- name: FnlOwl Plans Pricing
  plan_count: 3
  slug: fnlowl-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: FnlOwl API Rules
  rule_count: 31
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 5
  slug: fnlowl-com-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fnlowl-com/fnlowl-com-2026-12-08T210303.png
security:
- kind: authentication
  name: FnlOwl Authentication
  slug: fnlowl-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FnlOwl Domain Security
  slug: fnlowl-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fnlowl-com
tags:
- Lead Capture
- Email Automation
- Software-as-a-Service
- Marketing Tools
- Small Business
website: https://fnlowl.com/
---
