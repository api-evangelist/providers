---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Facebook Lead Ads Agentic Access
  operation_count: 9
  slug: facebook-lead-ads-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: Graph API endpoints for managing Facebook and Instagram lead generation forms, retrieving captured leads, exporting bulk lead data, and subscribing to leadgen webhooks. Authentication uses Page access
  name: Meta Marketing API - Lead Ads
  slug: graph-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Bulk Leads API from Facebook Lead Ads — 1 operation(s) for bulk leads.
  name: Facebook Lead Ads Bulk Leads API
  phrasing_intents:
  - id: bulkDownloadLeads
    intent: Download leads for a lead form
    question: How do I export leads captured on a lead gen form?
  phrasing_ops: 1
  slug: facebook-lead-ads-bulk-leads-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Leadgen Forms API from Facebook Lead Ads — 1 operation(s) for leadgen forms.
  name: Facebook Lead Ads Leadgen Forms API
  phrasing_intents:
  - id: listLeadGenForms
    intent: List lead gen forms on a Page
    question: Which lead generation forms exist on my Facebook Page?
  - id: createLeadGenForm
    intent: Create a lead gen form on a Page
    question: How do I create a new lead generation form on a Page?
  phrasing_ops: 2
  slug: facebook-lead-ads-leadgen-forms-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Leads API from Facebook Lead Ads — 2 operation(s) for leads.
  name: Facebook Lead Ads Leads API
  phrasing_intents:
  - id: listLeadsForForm
    intent: List leads captured by a lead form
    question: Which leads did my lead form capture?
  - id: listLeadsForAd
    intent: List leads from a lead gen ad
    question: What leads came in from a lead gen ad?
  phrasing_ops: 2
  slug: facebook-lead-ads-leads-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Meta Marketing API Lead Ads API from Facebook Lead Ads — 2 operation(s) for meta marketing api lead ads.
  name: Facebook Lead Ads Meta Marketing API Lead Ads API
  phrasing_intents:
  - id: getLeadGenForm
    intent: Get a lead gen form
    question: How do I see the details of a lead generation form?
  - id: getLead
    intent: Get a single lead
    question: How do I retrieve one lead from a lead gen form?
  phrasing_ops: 2
  slug: facebook-lead-ads-meta-marketing-api-lead-ads-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Subscribed Apps API from Facebook Lead Ads — 1 operation(s) for subscribed apps.
  name: Facebook Lead Ads Subscribed Apps API
  phrasing_intents:
  - id: pageSubscribedApps
    intent: Subscribe an app to a Page for leadgen webhooks
    question: How do I get my app notified when leads come in from a Page's lead gen forms?
  phrasing_ops: 1
  slug: facebook-lead-ads-subscribed-apps-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Subscriptions API from Facebook Lead Ads — 1 operation(s) for subscriptions.
  name: Facebook Lead Ads Subscriptions API
  phrasing_intents:
  - id: subscribeAppWebhook
    intent: Subscribe an app to leadgen webhook events
    question: How do I get my app notified when leads are captured?
  phrasing_ops: 1
  slug: facebook-lead-ads-subscriptions-api
artifact_total: 28
asyncapis:
- description: ''
  name: Facebook Lead Ads Webhooks
  slug: facebook-lead-ads-webhooks
collections:
- collection_type: open
  name: Meta Marketing API - Lead Ads Bulk Leads API
  slug: open-facebook-lead-ads-bulk-leads-api
- collection_type: open
  name: Meta Marketing API - Lead Ads Bulk Leads Leadgen Forms API
  slug: open-facebook-lead-ads-leadgen-forms-api
- collection_type: open
  name: Meta Marketing API - Lead Ads Bulk Leads API
  slug: open-facebook-lead-ads-leads-api
- collection_type: open
  name: Meta Marketing API - Lead Ads Bulk Leads Meta Marketing API Lead Ads API
  slug: open-facebook-lead-ads-meta-marketing-api-lead-ads-api
- collection_type: open
  name: Meta Marketing API - Lead Ads Bulk Leads Subscribed Apps API
  slug: open-facebook-lead-ads-subscribed-apps-api
- collection_type: open
  name: Meta Marketing API - Lead Ads Bulk Leads Subscriptions API
  slug: open-facebook-lead-ads-subscriptions-api
- collection_type: open
  name: Meta Marketing API - Lead Ads
  slug: open-facebook-lead-ads
common:
- group: other
  href: https://artifacts.apis.io/facebook-lead-ads/capabilities/facebook-lead-ads-capability-edges.yml
  title: Facebook Lead Ads Business Capability Map
  type: CapabilityMap
  url: capabilities/facebook-lead-ads-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/facebook-lead-ads/agentic-access/facebook-lead-ads-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/facebook-lead-ads-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/facebook-lead-ads/authentication/facebook-lead-ads-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facebook-lead-ads-authentication.yml
- group: auth
  href: https://artifacts.apis.io/facebook-lead-ads/scopes/facebook-lead-ads-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/facebook-lead-ads-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.facebook.com/business/ads/lead-ads
- group: docs
  title: ''
  type: Documentation
  url: https://developers.facebook.com/docs/marketing-api/guides/lead-ads/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.facebook.com
- group: other
  title: ''
  type: Marketing API
  url: https://developers.facebook.com/docs/marketing-api/
- group: start
  title: ''
  type: SignUp
  url: https://developers.facebook.com/async/registration/
- group: other
  title: ''
  type: App Dashboard
  url: https://developers.facebook.com/apps/
- group: operate
  title: ''
  type: Support
  url: https://developers.facebook.com/support/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.facebook.com/llms.txt
- group: build
  href: https://artifacts.apis.io/facebook-lead-ads/packages/facebook-lead-ads-packages.yml
  title: ''
  type: Packages
  url: packages/facebook-lead-ads-packages.yml
- group: build
  href: https://artifacts.apis.io/facebook-lead-ads/packages/facebook-lead-ads-packages.yml
  title: ''
  type: SDKs
  url: packages/facebook-lead-ads-packages.yml
- group: agent
  href: https://artifacts.apis.io/facebook-lead-ads/well-known/facebook-lead-ads-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facebook-lead-ads-well-known.yml
- group: agent
  href: https://artifacts.apis.io/facebook-lead-ads/mcp/facebook-lead-ads-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/facebook-lead-ads-mcp.yml
- group: build
  href: https://artifacts.apis.io/facebook-lead-ads/mcp/facebook-lead-ads-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/facebook-lead-ads-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/facebook-lead-ads/llms/facebook-lead-ads-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facebook-lead-ads-llms.txt
- group: design
  href: https://artifacts.apis.io/facebook-lead-ads/conformance/facebook-lead-ads-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facebook-lead-ads-conformance.yml
- group: design
  href: https://artifacts.apis.io/facebook-lead-ads/errors/facebook-lead-ads-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/facebook-lead-ads-problem-types.yml
- group: design
  href: https://artifacts.apis.io/facebook-lead-ads/lifecycle/facebook-lead-ads-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/facebook-lead-ads-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://metastatus.com/marketing-api
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.facebook.com/docs/graph-api/guides/versioning
- group: operate
  href: https://artifacts.apis.io/facebook-lead-ads/changelog/facebook-lead-ads-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/facebook-lead-ads-changelog.yml
- group: auth
  href: https://artifacts.apis.io/facebook-lead-ads/security/facebook-lead-ads-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facebook-lead-ads-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/facebook-lead-ads/security/facebook-lead-ads-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/facebook-lead-ads-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.meta.com/
- group: start
  href: https://artifacts.apis.io/facebook-lead-ads/sandbox/facebook-lead-ads-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/facebook-lead-ads-sandbox.yml
- group: design
  href: https://artifacts.apis.io/facebook-lead-ads/conventions/facebook-lead-ads-conventions.yml
  title: ''
  type: Conventions
  url: conventions/facebook-lead-ads-conventions.yml
- group: build
  href: https://artifacts.apis.io/facebook-lead-ads/cli/facebook-lead-ads-cli.yml
  title: ''
  type: CLI
  url: cli/facebook-lead-ads-cli.yml
- group: design
  href: https://artifacts.apis.io/facebook-lead-ads/data-model/facebook-lead-ads-data-model.yml
  title: ''
  type: DataModel
  url: data-model/facebook-lead-ads-data-model.yml
- group: design
  href: https://artifacts.apis.io/facebook-lead-ads/asyncapi/facebook-lead-ads-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/facebook-lead-ads-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/facebook-lead-ads/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/facebook-lead-ads/rate-limits/facebook-lead-ads-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/facebook-lead-ads-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/facebook-lead-ads/plans/facebook-lead-ads-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facebook-lead-ads-plans-pricing.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.facebook.com/docs/marketing-api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.facebook.com/docs/marketing-api/get-started
- group: company
  title: ''
  type: Blog
  url: https://developers.facebook.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/facebook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.facebook.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.facebook.com/privacy/policy/
- group: commercial
  href: https://artifacts.apis.io/facebook-lead-ads/terms/facebook-lead-ads-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facebook-lead-ads-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facebook-lead-ads/privacy/facebook-lead-ads-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facebook-lead-ads-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/facebook-lead-ads/deprecation/facebook-lead-ads-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/facebook-lead-ads-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/facebook-lead-ads/eligibility/facebook-lead-ads-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facebook-lead-ads-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/facebook-lead-ads/data-license/facebook-lead-ads-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/facebook-lead-ads-data-license.yml
created: '2026-05-11'
description: Facebook Lead Ads (part of the Meta Marketing API) lets advertisers create instant lead-generation forms on Facebook and Instagram and programmatically retrieve the leads captured through those forms. Through the Meta Graph API developers can list lead generation forms on a Page, read submitted leads, download bulk lead exports, and subscribe to webhooks for real-time lead delivery. Authentication uses Page access tokens issued via Facebook Login / Meta Business Login with the leads_retrieval, pages_show_list, and pages_manage_ads permissions.
finops:
- has_sources: true
  method: derived
  name: Facebook Lead Ads Finops
  primary_unit: ''
  service_category: ''
  slug: facebook-lead-ads-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/facebook-lead-ads.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.facebook.com over HTTP requiring OAuth.
  name: Meta Ads MCP Server
  slug: meta-ads-mcp-server
modified: '2026-08-14'
name: Facebook Lead Ads
nav: Providers
network: true
overview: 'Facebook Lead Ads publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bulk Leads API, Leadgen Forms API, Leads API, and 4 more. Tagged areas include Advertising, Lead Generation, Lead Ads, Marketing API, and Facebook.


  The Facebook Lead Ads catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Facebook Lead Ads'' developer surface includes authentication, documentation, signup flow, support, changelog, sandbox, CLI, and 39 more developer resources.'
plans:
- name: Facebook Lead Ads Plans Pricing
  plan_count: 0
  slug: facebook-lead-ads-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 10
  name: Facebook Lead Ads Rate Limits
  slug: facebook-lead-ads-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Facebook Lead Ads API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: facebook-lead-ads-rules
scopes:
- name: Facebook Lead Ads Scopes
  scope_count: 6
  slug: facebook-lead-ads-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.26
      facet: regulatory
      mean: 15.1
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.03
  coverage:
    artifact_dirs: 41
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 54.6
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 76.2
  previous_composite: 61.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/facebook-lead-ads/facebook-lead-ads-2026-06-20T181004.png
security:
- kind: authentication
  name: Facebook Lead Ads Authentication
  slug: facebook-lead-ads-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Facebook Lead Ads Domain Security
  slug: facebook-lead-ads-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Facebook Lead Ads Vulnerability Disclosure
  slug: facebook-lead-ads-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: Create and inspect lead generation forms
  slug: facebook-lead-ads-manage-leadgen-forms
  url: https://artifacts.apis.io/facebook-lead-ads/skills/facebook-lead-ads-manage-leadgen-forms.md
- name: Retrieve leads from a Facebook lead ad form
  slug: facebook-lead-ads-retrieve-leads
  url: https://artifacts.apis.io/facebook-lead-ads/skills/facebook-lead-ads-retrieve-leads.md
- name: Subscribe to real-time leadgen webhooks
  slug: facebook-lead-ads-subscribe-leadgen-webhook
  url: https://artifacts.apis.io/facebook-lead-ads/skills/facebook-lead-ads-subscribe-leadgen-webhook.md
slug: facebook-lead-ads
tags:
- Advertising
- Lead Generation
- Lead Ads
- Marketing API
- Facebook
- Instagram
- Meta
- Webhook
website: https://www.facebook.com/business/ads/lead-ads
---
