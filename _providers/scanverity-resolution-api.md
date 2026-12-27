---
access_model:
  confidence: high
  gated: partner
  gated_source:
  - provider-correction
  - x-access
  label: Private beta · Approval required
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - x-access
  - https://scanverity.com/en/pricing
  - https://scanverity.com/resolution-api/changelog.md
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
    cli: na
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Scanverity Resolution API Agentic Access
  operation_count: 9
  slug: scanverity-resolution-api-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://scanverity.com
  baseurl_source: declared
  description: Create and poll account-scoped assessment resources.
  name: Scanverity Resolution API Resolution assessments API
  phrasing_intents:
  - id: createResolutionAssessment
    intent: Request a market resolution assessment
    question: How do I get a market's resolution assessed?
  - id: getResolutionAssessment
    intent: Read a resolution assessment
    question: Has my resolution assessment finished?
  phrasing_ops: 2
  slug: scanverity-resolution-api-resolution-assessments-api
- baseURL: https://scanverity.com
  baseurl_source: declared
  description: Read account-scoped monthly reconciled usage totals and their cursor-paginated evidence events.
  name: Scanverity Resolution API Resolution usage API
  phrasing_intents:
  - id: getResolutionUsageSummary
    intent: Read reconciled monthly usage totals
    question: How many resolved cases has my account used this month?
  - id: listResolutionUsageEvents
    intent: List reconciled usage evidence events
    question: What resolved case events were released this month?
  phrasing_ops: 2
  slug: scanverity-resolution-api-resolution-usage-api
- baseURL: https://scanverity.com
  baseurl_source: declared
  description: Register account- and environment-scoped signed endpoints, inspect append-only delivery evidence and request non-billable redelivery.
  name: Scanverity Resolution API Webhook endpoints API
  phrasing_intents:
  - id: createResolutionWebhookEndpoint
    intent: Register a signed webhook endpoint
    question: How do I register a webhook that gets signed resolution events?
  - id: listResolutionWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: deleteResolutionWebhookEndpoint
    intent: Remove a webhook endpoint
    question: How do I stop receiving webhook events by removing an endpoint?
  - id: listResolutionWebhookDeliveries
    intent: List webhook delivery evidence
    question: Did my webhook endpoint receive a resolution event?
  - id: redeliverResolutionWebhook
    intent: Request a manual redelivery of a webhook
    question: Can I resend a webhook event that failed to deliver?
  phrasing_ops: 5
  slug: scanverity-resolution-api-webhook-endpoints-api
artifact_total: 28
asyncapis:
- description: ''
  name: Scanverity Resolution Api Webhooks
  slug: scanverity-resolution-api-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/scanverity-resolution-api/agentic-access/scanverity-resolution-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scanverity-resolution-api-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scanverity-resolution-api/finops/scanverity-resolution-api-finops.yml
  title: ''
  type: FinOps
  url: finops/scanverity-resolution-api-finops.yml
- group: design
  href: https://artifacts.apis.io/scanverity-resolution-api/rules/scanverity-resolution-api-rules.yml
  title: ''
  type: Spectral
  url: rules/scanverity-resolution-api-rules.yml
- group: design
  href: https://artifacts.apis.io/scanverity-resolution-api/json-ld/scanverity-resolution-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scanverity-resolution-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/scanverity-resolution-api/vocabulary/scanverity-resolution-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scanverity-resolution-api-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/scanverity-resolution-api/changelog/scanverity-resolution-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scanverity-resolution-api-changelog.yml
- group: other
  href: https://artifacts.apis.io/scanverity-resolution-api/hosts/scanverity-resolution-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scanverity-resolution-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/scanverity-resolution-api/integrations/scanverity-resolution-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/scanverity-resolution-api-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/scanverity-resolution-api/mcp/scanverity-resolution-api-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/scanverity-resolution-api-hosted-mcp.yml
- group: agent
  title: Scanverity hosted MCP server
  type: MCPServer
  url: https://scanverity.com/mcp
- group: commercial
  href: https://artifacts.apis.io/scanverity-resolution-api/plans/scanverity-resolution-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scanverity-resolution-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scanverity-resolution-api/rate-limits/scanverity-resolution-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scanverity-resolution-api-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/scanverity-resolution-api/capabilities/scanverity-resolution-api-capability-edges.yml
  title: Scanverity Resolution API Business Capability Map
  type: CapabilityMap
  url: capabilities/scanverity-resolution-api-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/scanverity-resolution-api/overlays/scanverity-resolution-api-resolution-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scanverity-resolution-api-resolution-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/scanverity-resolution-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.scanverity.com/
- group: auth
  href: https://artifacts.apis.io/scanverity-resolution-api/security/scanverity-resolution-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scanverity-resolution-api-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://scanverity.com/en/resolution-api
- group: docs
  title: ''
  type: Documentation
  url: https://scanverity.com/resolution-api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://scanverity.com/resolution-api/docs
- group: agent
  href: https://artifacts.apis.io/scanverity-resolution-api/llms/scanverity-resolution-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scanverity-resolution-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/scanverity-resolution-api/well-known/scanverity-resolution-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scanverity-resolution-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/scanverity-resolution-api/well-known/scanverity-resolution-api-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/scanverity-resolution-api-api-catalog.json
- group: other
  title: ''
  type: X-APIsJSON
  url: https://scanverity.com/apis.json
- group: commercial
  title: ''
  type: Pricing
  url: https://scanverity.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://scanverity.com/en/signup
- group: start
  title: ''
  type: Login
  url: https://scanverity.com/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scanverity.com/en/legal/resolution-api-addendum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scanverity.com/en/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://scanverity.com/en/contact
- group: company
  title: ''
  type: Blog
  url: https://scanverity.com/research
- group: company
  title: ''
  type: BlogRSS
  url: https://scanverity.com/feed.xml
- group: commercial
  href: https://artifacts.apis.io/scanverity-resolution-api/terms/scanverity-resolution-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scanverity-resolution-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scanverity-resolution-api/privacy/scanverity-resolution-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scanverity-resolution-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scanverity-resolution-api/eligibility/scanverity-resolution-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scanverity-resolution-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scanverity-resolution-api/ai-preferences/scanverity-resolution-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scanverity-resolution-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scanverity-resolution-api/data-license/scanverity-resolution-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scanverity-resolution-api-data-license.yml
created: '2026-09-04'
description: An independent Polymarket intelligence platform, operated by KotIQ OÜ, providing resolution-risk assessments on prediction markets through a documented OpenAPI 3.1 REST API. Resolution risk is the chance a market settles in a way its title does not lead a reader to expect — ambiguous rule language, an unverifiable resolution source, or a title that diverges from the rules. The API is an async create-and-poll surface with signed webhooks, a deterministic sandbox fixture catalog, a reconciled usage ledger, four deny-by-default token scopes and a required Idempotency-Key on its only billable write. The contract, an APIs.json index and an RFC 9727 api-catalog are all publicly retrievable; runtime access is private beta and feature-gated, so live calls require an entitled, allowlisted account. Read-only research only — no order placement, no custody, no trading advice.
examples:
- key_count: 7
  name: Scanverity Resolution API Examples
  slug: scanverity-resolution-api-examples
finops:
- has_sources: true
  method: derived
  name: Scanverity Resolution API Finops
  primary_unit: newly released assessment
  service_category: ''
  slug: scanverity-resolution-api-finops
  template: false
image: https://scanverity.com/icon-512.png
json_schemas:
- name: Assessment
  property_count: 0
  slug: scanverity-resolution-api-assessment
- name: CreateAssessmentRequest
  property_count: 3
  slug: scanverity-resolution-api-create-assessment-request
- name: RegisterWebhookEndpointRequest
  property_count: 3
  slug: scanverity-resolution-api-register-webhook-endpoint-request
- name: ResolutionUsageEventsPage
  property_count: 6
  slug: scanverity-resolution-api-resolution-usage-events-page
- name: ResolutionUsageSummary
  property_count: 4
  slug: scanverity-resolution-api-resolution-usage-summary
- name: WebhookDelivery
  property_count: 12
  slug: scanverity-resolution-api-webhook-delivery
- name: WebhookEndpointCreated
  property_count: 11
  slug: scanverity-resolution-api-webhook-endpoint-created
- name: WebhookEndpoint
  property_count: 11
  slug: scanverity-resolution-api-webhook-endpoint
jsonld:
- class_count: 36
  name: Scanverity Resolution Api Context
  property_count: 104
  slug: scanverity-resolution-api-context
layout: provider
mcp_servers:
- description: Scanverity's own hosted MCP server (registry com.scanverity/resolution-rules). Requires an approved account; setup at https://scanverity.com/connectors. Adding the connector does not grant API or paid
  name: Scanverity hosted MCP server
  slug: scanverity-hosted-mcp-server
modified: '2026-12-05'
name: Scanverity Resolution API
nav: Providers
network: true
overview: 'Scanverity Resolution API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Resolution assessments API, Resolution usage API, and Webhook endpoints API. Tagged areas include Prediction Markets, Resolution Risk, Market Intelligence, Due Diligence, and Webhook.


  The Scanverity Resolution API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Scanverity Resolution API''s developer surface includes changelog, documentation, API reference, pricing, signup flow, support, engineering blog, and 30 more developer resources.'
plans:
- name: Scanverity Resolution API Plans Pricing
  plan_count: 13
  slug: scanverity-resolution-api-plans-pricing
- name: Scanverity Resolution API Price Estimates
  plan_count: 0
  slug: scanverity-resolution-api-price-estimates
random_paper: 8
rate_limits:
- limit_count: 4
  name: Scanverity Resolution API Rate Limits
  slug: scanverity-resolution-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Scanverity Resolution API API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: scanverity-resolution-api-rules
scopes:
- name: Scanverity Resolution API Scopes
  scope_count: 4
  slug: scanverity-resolution-api-scopes
  summary_line: 4 scopes · bearer token (not OAuth)
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.61
  coverage:
    artifact_dirs: 46
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 87.2
    developer_ergonomics: 52.9
    discoverability: 81.7
    operational_transparency: 57.1
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scanverity-resolution-api/scanverity-resolution-api-2026-10-11T125534.png
security:
- kind: authentication
  name: Scanverity Resolution API Authentication
  slug: scanverity-resolution-api-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Scanverity Resolution API Domain Security
  slug: scanverity-resolution-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: scanverity-assess-market
  slug: scanverity-resolution-api-assess-market
  url: https://artifacts.apis.io/scanverity-resolution-api/skills/scanverity-resolution-api-assess-market.md
- name: scanverity-sandbox-fixtures
  slug: scanverity-resolution-api-sandbox
  url: https://artifacts.apis.io/scanverity-resolution-api/skills/scanverity-resolution-api-sandbox.md
- name: scanverity-reconcile-usage
  slug: scanverity-resolution-api-usage-reconciliation
  url: https://artifacts.apis.io/scanverity-resolution-api/skills/scanverity-resolution-api-usage-reconciliation.md
- name: scanverity-manage-webhooks
  slug: scanverity-resolution-api-webhooks
  url: https://artifacts.apis.io/scanverity-resolution-api/skills/scanverity-resolution-api-webhooks.md
slug: scanverity-resolution-api
tags:
- Prediction Markets
- Resolution Risk
- Market Intelligence
- Due Diligence
- Webhook
- OpenAPI
- Fintech
- Risk Analytics
- Polymarket
- Event Contracts
website: https://www.scanverity.com/
---
