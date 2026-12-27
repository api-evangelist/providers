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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Converly Agentic Access
  operation_count: 44
  slug: converly-io-agentic-access
  summary_line: 44 operations · 24 acting
api_count: 1
apis:
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Action Types API from Converly — 1 operation(s) for action types.
  name: Converly Action Types API
  slug: converly-io-action-types-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Billing API from Converly — 1 operation(s) for billing.
  name: Converly Billing API
  slug: converly-io-billing-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Destination Types API from Converly — 1 operation(s) for destination types.
  name: Converly Destination Types API
  slug: converly-io-destination-types-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Destinations API from Converly — 4 operation(s) for destinations.
  name: Converly Destinations API
  slug: converly-io-destinations-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Events API from Converly — 2 operation(s) for events.
  name: Converly Events API
  slug: converly-io-events-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Flows API from Converly — 5 operation(s) for flows.
  name: Converly Flows API
  slug: converly-io-flows-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Handoffs API from Converly — 3 operation(s) for handoffs.
  name: Converly Handoffs API
  slug: converly-io-handoffs-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Invoices API from Converly — 1 operation(s) for invoices.
  name: Converly Invoices API
  slug: converly-io-invoices-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Plans API from Converly — 1 operation(s) for plans.
  name: Converly Plans API
  slug: converly-io-plans-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Signup API from Converly — 1 operation(s) for signup.
  name: Converly Signup API
  slug: converly-io-signup-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Site Integrations API from Converly — 3 operation(s) for site integrations.
  name: Converly Site Integrations API
  slug: converly-io-site-integrations-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Sites API from Converly — 5 operation(s) for sites.
  name: Converly Sites API
  slug: converly-io-sites-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Subscription API from Converly — 2 operation(s) for subscription.
  name: Converly Subscription API
  slug: converly-io-subscription-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Test Event API from Converly — 1 operation(s) for test event.
  name: Converly Test Event API
  slug: converly-io-test-event-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Trigger Types API from Converly — 1 operation(s) for trigger types.
  name: Converly Trigger Types API
  slug: converly-io-trigger-types-api
- baseURL: https://app.converly.io/api/v1
  baseurl_source: declared
  description: The Usage API from Converly — 1 operation(s) for usage.
  name: Converly Usage API
  slug: converly-io-usage-api
artifact_total: 47
common:
- group: other
  href: https://artifacts.apis.io/converly-io/capabilities/converly-io-capability-edges.yml
  title: Converly Business Capability Map
  type: CapabilityMap
  url: capabilities/converly-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/converly-io/agentic-access/converly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/converly-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/converly-io/rate-limits/converly-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/converly-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/converly-io/plans/converly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/converly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/converly-io/rules/converly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/converly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/converly-io/json-ld/converly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/converly-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/converly-io/vocabulary/converly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/converly-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/converly-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/converly-io/data-model/converly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/converly-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/converly-io/cli/converly-io-cli.yml
  title: ''
  type: CLI
  url: cli/converly-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/converly-io/changelog/converly-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/converly-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/converly-io/conventions/converly-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/converly-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/converly-io/conventions/converly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/converly-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://converly.io/security
- group: design
  href: https://artifacts.apis.io/converly-io/lifecycle/converly-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/converly-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/converly-io/errors/converly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/converly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/converly-io/conformance/converly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/converly-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/converly-io/overlays/converly-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/converly-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/converly-io/llms/converly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/converly-io-llms.txt
- group: build
  href: https://artifacts.apis.io/converly-io/mcp/converly-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/converly-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/converly-io/well-known/converly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/converly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/converly-io/hosts/converly-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/converly-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/converly-io/integrations/converly-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/converly-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/converly-io/vendors/converly-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/converly-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/converly-io/packages/converly-io-packages.yml
  title: ''
  type: SDKs
  url: packages/converly-io-packages.yml
- group: build
  href: https://artifacts.apis.io/converly-io/packages/converly-io-packages.yml
  title: ''
  type: Packages
  url: packages/converly-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/converly-io/authentication/converly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/converly-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://converly.io/
- group: auth
  href: https://artifacts.apis.io/converly-io/security/converly-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/converly-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/converly-io/security/converly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/converly-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.converly.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.converly.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.converly.io/api-spec
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.converly.io/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.converly.io/changelog
- group: build
  title: ''
  type: CLI
  url: https://developers.converly.io/cli
- group: agent
  title: ''
  type: MCPServer
  url: https://developers.converly.io/mcp
- group: operate
  title: ''
  type: Support
  url: https://help.converly.io/
- group: operate
  title: ''
  type: Contact
  url: https://converly.io/contact
- group: company
  title: ''
  type: Blog
  url: https://converly.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://converly.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.converly.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.converly.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.converly.io
- group: auth
  title: ''
  type: Security
  url: https://converly.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://converly.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://converly.io/privacy-policy
- group: company
  title: ''
  type: About
  url: https://converly.io/about-us
- group: commercial
  href: https://artifacts.apis.io/converly-io/terms/converly-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/converly-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/converly-io/privacy/converly-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/converly-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/converly-io/compliance/converly-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/converly-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/converly-io/eligibility/converly-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/converly-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/converly-io/ai-preferences/converly-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/converly-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/converly-io/data-license/converly-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/converly-io-data-license.yml
created: '2026-11-04'
description: Converly (converly.io) is a no-code conversion tracking service that sends conversions to ad platforms and analytics tools (Google Ads, Google Analytics, Meta Ads, LinkedIn Ads, TikTok Ads and others) when a website visitor submits a form, books a meeting or starts a chat, using flows instead of hand-built tags. Founded in 2022 by Aaron Beashel, it publishes a developer portal with a REST API (base URL https://app.converly.io/api/v1, bearer API keys) for sites, conversion flows, destinations and events, plus a CLI and an MCP server for AI agents.
image: https://converly.io/icon.png
json_schemas:
- name: ActionTypesResponse
  property_count: 1
  slug: converly-io-action-types-response
- name: CreateDestinationBody
  property_count: 0
  slug: converly-io-create-destination-body
- name: Destination
  property_count: 8
  slug: converly-io-destination
- name: DestinationTypesResponse
  property_count: 1
  slug: converly-io-destination-types-response
- name: Event
  property_count: 8
  slug: converly-io-event
- name: Flow
  property_count: 14
  slug: converly-io-flow
- name: Handoff
  property_count: 9
  slug: converly-io-handoff
- name: InstallStatus
  property_count: 6
  slug: converly-io-install-status
- name: PaginatedEvents
  property_count: 4
  slug: converly-io-paginated-events
- name: PaginatedInvoices
  property_count: 3
  slug: converly-io-paginated-invoices
- name: PaginatedPlans
  property_count: 3
  slug: converly-io-paginated-plans
- name: SetupIntentResponse
  property_count: 2
  slug: converly-io-setup-intent-response
- name: SignupRequest
  property_count: 5
  slug: converly-io-signup-request
- name: SignupResponse
  property_count: 5
  slug: converly-io-signup-response
- name: SiteIntegration
  property_count: 12
  slug: converly-io-site-integration
- name: SiteIntegrationUninstallResponse
  property_count: 3
  slug: converly-io-site-integration-uninstall-response
- name: Subscription
  property_count: 15
  slug: converly-io-subscription
- name: TestEventBody
  property_count: 6
  slug: converly-io-test-event-body
- name: TestEventResult
  property_count: 7
  slug: converly-io-test-event-result
- name: TriggerTypesResponse
  property_count: 1
  slug: converly-io-trigger-types-response
- name: Usage
  property_count: 8
  slug: converly-io-usage
jsonld:
- class_count: 60
  name: Converly Io Context
  property_count: 161
  slug: converly-io-context
layout: provider
mcp_servers:
- description: ''
  name: Converly MCP Server
  slug: mcp
modified: '2026-11-04'
name: Converly
nav: Providers
network: true
overview: 'Converly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Action Types API, Billing API, Destination Types API, and 13 more. Tagged areas include Company, Conversion Tracking, Marketing, Advertising, and Analytics.


  The Converly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Converly''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 47 more developer resources.'
plans:
- name: Converly Plans Pricing
  plan_count: 3
  slug: converly-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Converly Rate Limits
  slug: converly-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Converly API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 6
  slug: converly-io-rules
score:
  band: exemplar
  composite: 74.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.58
  coverage:
    artifact_dirs: 39
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 71.6
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 74.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Converly Authentication
  slug: converly-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Converly Domain Security
  slug: converly-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Converly Trust Center
  slug: converly-io-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 1
skills:
- name: converly
  slug: converly-io-converly-agent
  url: https://artifacts.apis.io/converly-io/skills/converly-io-converly-agent.md
slug: converly-io
tags:
- Company
- Conversion Tracking
- Marketing
- Advertising
- Analytics
- MCP
- REST API
website: https://converly.io/
---
