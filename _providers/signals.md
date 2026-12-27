---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Signals Agentic Access
  operation_count: 79
  slug: signals-agentic-access
  summary_line: 79 operations · 1 acting
api_count: 1
apis:
- description: Remote Model Context Protocol endpoint at api.returnsignals.com/mcp, advertised by the provider's OAuth protected-resource and authorization-server metadata. It requires an OAuth bearer token from the
  name: Signals MCP Server
  slug: signals-mcp
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The Analytics API from Signals, for analytics.
  name: Signals Analytics API
  slug: signals-analytics-api
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The Campaigns API from Signals, for campaigns.
  name: Signals Campaigns API
  slug: signals-campaigns-api
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The Catalog API from Signals, for catalog.
  name: Signals Catalog API
  slug: signals-catalog-api
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The Connections API from Signals, for connections.
  name: Signals Connections API
  slug: signals-connections-api
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The Conversations API from Signals, for conversations.
  name: Signals Conversations API
  slug: signals-conversations-api
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The Customers API from Signals, for customers.
  name: Signals Customers API
  slug: signals-customers-api
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The Orders API from Signals, for orders.
  name: Signals Orders API
  slug: signals-orders-api
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The Organization and agent settings API from Signals, for organization and agent settings.
  name: Signals Organization and agent settings API
  slug: signals-organization-and-agent-settings-api
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The Phone lines API from Signals, for phone lines.
  name: Signals Phone lines API
  slug: signals-phone-lines-api
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The Returns API from Signals, for returns.
  name: Signals Returns API
  slug: signals-returns-api
- baseURL: https://api.returnsignals.com
  baseurl_source: declared
  description: The settings API from Signals, for settings.
  name: Signals Settings API
  slug: signals-settings-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/signals/mcp/signals-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signals-mcp.yml
- group: agent
  href: https://artifacts.apis.io/signals/agentic-access/signals-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signals-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/signals/rate-limits/signals-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signals-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/signals/rules/signals-rules.yml
  title: ''
  type: Spectral
  url: rules/signals-rules.yml
- group: design
  href: https://artifacts.apis.io/signals/json-ld/signals-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signals-context.jsonld
- group: design
  href: https://artifacts.apis.io/signals/vocabulary/signals-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signals-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signals/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signals/data-model/signals-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signals-data-model.yml
- group: design
  href: https://artifacts.apis.io/signals/conventions/signals-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signals-conventions.yml
- group: operate
  href: https://artifacts.apis.io/signals/lifecycle/signals-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/signals-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signals/lifecycle/signals-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/signals-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signals/errors/signals-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signals-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signals/conformance/signals-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signals-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signals/llms/signals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signals-llms.txt
- group: auth
  href: https://artifacts.apis.io/signals/well-known/signals-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signals-security.txt
- group: auth
  href: https://artifacts.apis.io/signals/well-known/signals-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signals-app-security.txt
- group: auth
  href: https://artifacts.apis.io/signals/well-known/signals-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signals-api-security.txt
- group: agent
  href: https://artifacts.apis.io/signals/well-known/signals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signals-well-known.yml
- group: other
  href: https://artifacts.apis.io/signals/hosts/signals-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/signals-hosts.yml
- group: build
  href: https://artifacts.apis.io/signals/integrations/signals-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/signals-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/signals/authentication/signals-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signals-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signals/scopes/signals-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/signals-scopes.yml
- group: auth
  href: https://artifacts.apis.io/signals/security/signals-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signals-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signals/security/signals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.returnsignals.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.returnsignals.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.returnsignals.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.returnsignals.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.returnsignals.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.returnsignals.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.returnsignals.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.returnsignals.com/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.returnsignals.com/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.returnsignals.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.returnsignals.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://www.returnsignals.com/compliance
created: '2026-12-23'
description: 'Signals (operated by Material Model, Inc., doing business as Signals) is a post-purchase concierge platform for e-commerce brands, especially Shopify apparel retailers: an AI agent texts customers over iMessage, RCS and SMS after delivery, answers product and order questions, handles returns and exchanges, and hands off to people when needed, with results measured against randomized holdouts in the brand''s own order data. Its public REST API lets OAuth-authorized integrations read a merchant organization''s analytics, conversations, customers, orders, catalog, campaigns and connection settings.'
image: https://www.returnsignals.com/og-home-v2.jpg
json_schemas:
- name: AutomationSettingsResponse
  property_count: 16
  slug: signals-automation-settings-response
- name: CustomerDetailResponse
  property_count: 17
  slug: signals-customer-detail-response
- name: EngagementAnalyticsResponse
  property_count: 16
  slug: signals-engagement-analytics-response
- name: ExperimentResultsResponse
  property_count: 16
  slug: signals-experiment-results-response
- name: LoopIntegrationStatus
  property_count: 28
  slug: signals-loop-integration-status
- name: SupportCxResponse
  property_count: 13
  slug: signals-support-cx-response
jsonld:
- class_count: 120
  name: Signals Context
  property_count: 543
  slug: signals-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.returnsignals.com over streamable HTTP requiring OAuth.
  name: Signals MCP
  slug: signals-mcp
modified: '2026-12-23'
name: Signals
nav: Providers
network: true
overview: 'Signals publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Analytics API, Campaigns API, Catalog API, and 9 more. Tagged areas include Company, E-Commerce, Customer Experience, Messaging, and Returns.


  The Signals catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Signals'' developer surface includes authentication, documentation, API reference, engineering blog, and 32 more developer resources.'
plans:
- name: Signals Plans Pricing
  plan_count: 0
  slug: signals-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Signals Rate Limits
  slug: signals-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Signals API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 7
  slug: signals-rules
scopes:
- name: Signals Scopes
  scope_count: 7
  slug: signals-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 17.9
      score: 52.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.49
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 85.2
    developer_ergonomics: 32.0
    discoverability: 85.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 52.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Signals Authentication
  slug: signals-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Signals Domain Security
  slug: signals-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Signals Vulnerability Disclosure
  slug: signals-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: signals-connect-merchant
  slug: signals-connect-merchant
  url: https://artifacts.apis.io/signals/skills/signals-connect-merchant.md
- name: signals-customer-conversation-review
  slug: signals-customer-conversation-review
  url: https://artifacts.apis.io/signals/skills/signals-customer-conversation-review.md
- name: signals-post-delivery-outcomes
  slug: signals-post-delivery-outcomes
  url: https://artifacts.apis.io/signals/skills/signals-post-delivery-outcomes.md
slug: signals
tags:
- Company
- E-Commerce
- Customer Experience
- Messaging
- Returns
- Conversational AI
- Analytics
- Shopify
website: https://www.returnsignals.com
---
