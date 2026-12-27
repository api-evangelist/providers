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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: platfone-com Agentic Access
  operation_count: 18
  slug: platfone-com-agentic-access
  summary_line: 18 operations · 5 acting
api_count: 1
apis:
- baseURL: https://temp-number-api.com/api/v1
  baseurl_source: declared
  description: Activation report related operations.
  name: platfone-com Activation Report API
  phrasing_intents:
  - id: getActivationReportReasons
    intent: List reasons to report an activation
    question: Which reasons can I give when reporting an activation?
  - id: reportActivation
    intent: Report an activation
    question: How do I report a bad activation?
  - id: getReport
    intent: Get a report on an activation
    question: Has a report already been filed for this activation?
  - id: getReports
    intent: List reports on activations
    question: Which activations have been reported?
  phrasing_ops: 4
  slug: platfone-com-activation-report-api
- baseURL: https://temp-number-api.com/api/v1
  baseurl_source: declared
  description: The catalog includes endpoints used to retrieve lists of countries and services available for activation. The list of services is regularly updated, with new services added to the catalog as they beco
  name: platfone-com Catalog API
  phrasing_intents:
  - id: getCountries
    intent: List countries for SMS activation
    question: Which countries can I get temporary mobile numbers in?
  - id: getServices
    intent: List activation services
    question: What services can I activate a temporary number for?
  - id: getPopularServices
    intent: List popular activation services
    question: Which activation services are most popular?
  phrasing_ops: 3
  slug: platfone-com-catalog-api
- baseURL: https://temp-number-api.com/api/v1
  baseurl_source: declared
  description: 'The section includes endpoints for obtaining prices for activation. Various services have different activation costs, which also depend on the country of the mobile number being ordered. **All prices '
  name: platfone-com Prices API
  phrasing_intents:
  - id: getPrice
    intent: Get the price of a service in a country
    question: How much does a temporary number for a specific service cost in a given country?
  - id: getPriceByCountry
    intent: List service prices by country
    question: Which services are available in a country and what do they cost?
  - id: getPriceByService
    intent: List country prices for a service
    question: What countries and prices apply to a given service?
  phrasing_ops: 3
  slug: platfone-com-prices-api
- baseURL: https://temp-number-api.com/api/v1
  baseurl_source: declared
  description: SMS activation is a process used in registration, verification, or activation of user accounts, services, or software via SMS text message. This API may be used to automate the activation by receiving
  name: platfone-com SMS Activation API
  phrasing_intents:
  - id: newActivation
    intent: Order a temporary number for SMS activation
    question: How do I get a temporary phone number to receive an SMS for service activation?
  - id: getActivation
    intent: Check an activation's status and received SMS
    question: Has the SMS been received for my activation yet?
  - id: retryActivation
    intent: Overwrite the first received SMS
    question: Can I get a fresh SMS on a number that already received one?
  - id: cancelActivation
    intent: Cancel an active activation
    question: Can I cancel an activation before any SMS arrives?
  - id: finalizeActivation
    intent: Finalize an activation
    question: How do I stop further SMS messages after receiving one?
  - id: getActivationsHistory
    intent: List my activation history
    question: What activation numbers have I ordered recently?
  - id: getWhitelabelCustomersActivationHistory
    intent: List whitelabel customers' activation history
    question: Can I filter a whitelabel customer's activation history by status?
  phrasing_ops: 7
  slug: platfone-com-sms-activation-api
- baseURL: https://temp-number-api.com/api/v1
  baseurl_source: declared
  description: User account related operations.
  name: platfone-com User API
  phrasing_intents:
  - id: getUserBalance
    intent: Check my account balance
    question: How much money is left on my Platfone account?
  phrasing_ops: 1
  slug: platfone-com-user-api
- baseURL: https://temp-number-api.com/api/v1
  baseurl_source: declared
  description: Webhooks provide real-time notifications when significant state changes occur within the system. They enable external systems to react to updates without polling the API. For more details on setting u
  name: platfone-com Webhooks 📡 API
  slug: platfone-com-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Platfone Com Webhooks
  slug: platfone-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/platfone-com/capabilities/platfone-com-capability-edges.yml
  title: platfone-com Business Capability Map
  type: CapabilityMap
  url: capabilities/platfone-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/platfone-com/agentic-access/platfone-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/platfone-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/platfone-com/rate-limits/platfone-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/platfone-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/platfone-com/rules/platfone-com-rules.yml
  title: ''
  type: Spectral
  url: rules/platfone-com-rules.yml
- group: design
  href: https://artifacts.apis.io/platfone-com/json-ld/platfone-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/platfone-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/platfone-com/vocabulary/platfone-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/platfone-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/platfone-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/platfone-com/asyncapi/platfone-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/platfone-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/platfone-com/data-model/platfone-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/platfone-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/platfone-com/errors/platfone-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/platfone-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/platfone-com/conformance/platfone-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/platfone-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/platfone-com/llms/platfone-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/platfone-com-llms.txt
- group: build
  href: https://artifacts.apis.io/platfone-com/mcp/platfone-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/platfone-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/platfone-com/mcp/platfone-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/platfone-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/platfone-com/hosts/platfone-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/platfone-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/platfone-com/vendors/platfone-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/platfone-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://platfone.com/auth/create-account
- group: start
  title: ''
  type: GettingStarted
  url: https://platfone.com/docs/start-here/llms.txt
- group: auth
  href: https://artifacts.apis.io/platfone-com/security/platfone-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/platfone-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://platfone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://platfone.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://platfone.com/docs/api/overview/
- group: operate
  title: ''
  type: Support
  url: https://platfone.com/contact-us?type=support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/platfone-com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://platfone.com/compliance#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platfone.com/compliance#privacy
- group: commercial
  href: https://artifacts.apis.io/platfone-com/terms/platfone-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/platfone-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/platfone-com/privacy/platfone-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/platfone-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/platfone-com/eligibility/platfone-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/platfone-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/platfone-com/ai-preferences/platfone-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/platfone-com-ai-preferences.yml
created: '2026-10-30'
description: PlatFone provides a global platform of temporary phone numbers across 100+ countries, offering powerful SMS activation APIs, white‑label solutions, and retail platforms. It supports manual users, developers, and site owners with features like on‑demand number purchase, price‑quality preferences, automated activation via a reliable REST API, and built‑in quality filters. Competitive volume‑discount pricing and a simple web console enable quick refunds and spend tracking.
image: https://platfone.com/favicon.ico
json_schemas:
- name: Activation Report
  property_count: 3
  slug: platfone-com-activation-report-request-body
jsonld:
- class_count: 19
  name: Platfone Com Context
  property_count: 41
  slug: platfone-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.platfone.com requiring an API key.
  name: platfone-com MCP Server
  slug: platfone-com-mcp-yml
modified: '2026-10-30'
name: platfone-com
nav: Providers
network: true
overview: 'platfone-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Activation Report API, Catalog API, Prices API, and 3 more. Tagged areas include Company, Telecommunications, SMS, and Temporary-Numbers.


  The platfone-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  platfone-com''s developer surface includes signup flow, getting-started guide, documentation, API reference, support, and 25 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 3
  name: platfone-com Rate Limits
  slug: platfone-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: platfone-com API Rules
  rule_count: 17
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 0
  slug: platfone-com-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.36
      facet: regulatory
      mean: 20.4
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.92
  coverage:
    artifact_dirs: 41
    catalog_earned: 65.4
    catalog_earned_first_party: 12.0
    catalog_gap: 49.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 19.7
    contract_quality: 75.0
    developer_ergonomics: 34.3
    discoverability: 66.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/platfone-com/platfone-com-2026-11-03T141304.png
security:
- kind: authentication
  name: platfone-com Authentication
  slug: platfone-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: platfone-com Domain Security
  slug: platfone-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 6
skills:
- name: cancel-activation
  slug: platfone-com-cancel_activation
  url: https://artifacts.apis.io/platfone-com/skills/platfone-com-cancel_activation.md
- name: check-price
  slug: platfone-com-check_price
  url: https://artifacts.apis.io/platfone-com/skills/platfone-com-check_price.md
- name: check-sms
  slug: platfone-com-check_sms
  url: https://artifacts.apis.io/platfone-com/skills/platfone-com-check_sms.md
- name: get-balance
  slug: platfone-com-get_balance
  url: https://artifacts.apis.io/platfone-com/skills/platfone-com-get_balance.md
- name: order-number
  slug: platfone-com-order_number
  url: https://artifacts.apis.io/platfone-com/skills/platfone-com-order_number.md
- name: retry-activation
  slug: platfone-com-retry_activation
  url: https://artifacts.apis.io/platfone-com/skills/platfone-com-retry_activation.md
slug: platfone-com
tags:
- Company
- Telecommunications
- SMS
- Temporary-Numbers
website: https://platfone.com/
---
