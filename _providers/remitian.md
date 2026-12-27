---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Remitian Agentic Access
  operation_count: 15
  slug: remitian-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.remitian.com
  baseurl_source: declared
  description: Manage client accounts and their linked bank connections for tax payment processing.
  name: Remitian Accounts API
  slug: remitian-accounts-api
- baseURL: https://api.remitian.com
  baseurl_source: declared
  description: Access bank-grade audit logs that track every payment from initiation to completion for compliance and reconciliation.
  name: Remitian Audit Logs API
  slug: remitian-audit-logs-api
- baseURL: https://api.remitian.com
  baseurl_source: declared
  description: Retrieve and manage supported tax jurisdictions and their associated payment requirements and routing rules.
  name: Remitian Jurisdictions API
  slug: remitian-jurisdictions-api
- baseURL: https://api.remitian.com
  baseurl_source: declared
  description: Initiate, validate, and confirm tax payments across multiple jurisdictions through a single unified gateway.
  name: Remitian Payments API
  slug: remitian-payments-api
- baseURL: https://api.remitian.com
  baseurl_source: declared
  description: Manage webhook subscriptions for real-time payment status updates and event notifications.
  name: Remitian Webhooks API
  slug: remitian-webhooks-api
artifact_total: 39
asyncapis:
- description: Real-time webhook events from the Remitian Tax Payment API. These events provide status updates for tax payments as they move through initiation, validation, processing, and completion. All webhook de
  name: Remitian Tax Payment Events
  slug: remitian-tax-payment-asyncapi
- description: ''
  name: Remitian Webhooks
  slug: remitian-webhooks
collections:
- collection_type: open
  name: Remitian Tax Payment Accounts API
  slug: open-remitian-accounts-api
- collection_type: open
  name: Remitian Tax Payment Accounts Audit Logs API
  slug: open-remitian-audit-logs-api
- collection_type: open
  name: Remitian Tax Payment Accounts Jurisdictions API
  slug: open-remitian-jurisdictions-api
- collection_type: open
  name: Remitian Tax Payment Accounts Payments API
  slug: open-remitian-payments-api
- collection_type: open
  name: Remitian Tax Payment API
  slug: open-remitian-tax-payment
- collection_type: open
  name: Remitian Tax Payment Accounts Webhooks API
  slug: open-remitian-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/remitian/rules/remitian-rules.yml
  title: ''
  type: Spectral
  url: rules/remitian-rules.yml
- group: design
  href: https://artifacts.apis.io/remitian/rules/remitian-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/remitian-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/remitian/rules/remitian-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/remitian-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/remitian/json-ld/remitian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/remitian-context.jsonld
- group: design
  href: https://artifacts.apis.io/remitian/vocabulary/remitian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/remitian-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/remitian/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/remitian/asyncapi/remitian-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/remitian-webhooks.yml
- group: design
  href: https://artifacts.apis.io/remitian/data-model/remitian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/remitian-data-model.yml
- group: design
  href: https://artifacts.apis.io/remitian/errors/remitian-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/remitian-problem-types.yml
- group: design
  href: https://artifacts.apis.io/remitian/conformance/remitian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/remitian-conformance.yml
- group: agent
  href: https://artifacts.apis.io/remitian/llms/remitian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remitian-llms.txt
- group: other
  href: https://artifacts.apis.io/remitian/hosts/remitian-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/remitian-hosts.yml
- group: other
  href: https://artifacts.apis.io/remitian/vendors/remitian-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/remitian-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.remitian.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.remitian.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.remitian.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.remitian.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.remitian.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://remitian.com/developers/getting-started/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://remitian.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.remitian.com/api-reference/index
- group: commercial
  href: https://artifacts.apis.io/remitian/plans/remitian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remitian-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/remitian/rate-limits/remitian-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/remitian-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/remitian/finops/remitian-finops.yml
  title: ''
  type: FinOps
  url: finops/remitian-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://remitian.com/blog/
- group: other
  href: https://artifacts.apis.io/remitian/capabilities/remitian-capability-edges.yml
  title: Remitian Business Capability Map
  type: X-CapabilityMap
  url: capabilities/remitian-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/remitian/agentic-access/remitian-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/remitian-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/remitian/security/remitian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remitian-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/remitian/authentication/remitian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/remitian-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/remitian
- group: company
  title: ''
  type: Website
  url: https://remitian.com
- group: operate
  title: ''
  type: Help Center
  url: https://help.remitian.com
- group: build
  title: ''
  type: Integrations
  url: https://remitian.com/integrations
- group: company
  title: ''
  type: Press
  url: https://www.cpapracticeadvisor.com/2026/03/20/remitian-raises-7-million-unveils-tax-payment-api/180028/
coverage:
  checked: '2026-12-21'
  detail: Provider documentation lists an API but no machine‑readable OpenAPI/AsyncAPI spec is publicly available.
  evidence:
  - status: 404
    url: https://api.remitian.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-24'
description: Remitian is a fintech platform providing embedded tax payment infrastructure for tax software providers and accounting firms. Often described as the "Stripe for tax," Remitian offers a developer-friendly API that acts as a unified gateway to multiple tax authorities, enabling automated, jurisdiction-aware payment processing. The platform raised $7M in seed funding in 2026 and enables partners to embed payment initiation, validation, and confirmation directly within their existing platforms, replacing manual government portal logins with automated payment infrastructure.
examples:
- key_count: 2
  name: Remitian Initiate Payment Example
  slug: remitian-initiate-payment-example
- key_count: 2
  name: Remitian List Jurisdictions Example
  slug: remitian-list-jurisdictions-example
- key_count: 2
  name: Remitian Validate Payment Example
  slug: remitian-validate-payment-example
finops:
- has_sources: false
  method: generated
  name: Remitian Finops
  primary_unit: request
  service_category: API
  slug: remitian-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/remitian.png
json_schemas:
- name: AccountCreateRequest
  property_count: 4
  slug: remitian-account-create-request
- name: Account
  property_count: 6
  slug: remitian-account
- name: AuditLogEntry
  property_count: 9
  slug: remitian-audit-log-entry
- name: Jurisdiction
  property_count: 8
  slug: remitian-jurisdiction
- name: Pagination
  property_count: 4
  slug: remitian-pagination
- name: PaymentInitiationRequest
  property_count: 8
  slug: remitian-payment-initiation-request
- name: Remitian Tax Payment
  property_count: 14
  slug: remitian-payment
- name: ValidationResult
  property_count: 3
  slug: remitian-validation-result
- name: WebhookSubscriptionRequest
  property_count: 2
  slug: remitian-webhook-subscription-request
- name: WebhookSubscription
  property_count: 6
  slug: remitian-webhook-subscription
json_structures:
- name: Remitian Payment Structure
  property_count: 0
  slug: remitian-payment-structure
jsonld:
- class_count: 0
  name: Remitian Context
  property_count: 6
  slug: remitian-context
layout: provider
modified: '2026-10-06'
name: Remitian
nav: Providers
network: true
overview: 'Remitian publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Audit Logs API, Jurisdictions API, and 2 more. Tagged areas include Tax, Payments, Fintech, Accounting, and Webhook.


  The Remitian catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Remitian''s developer surface includes support, getting-started guide, API reference, engineering blog, authentication, and 29 more developer resources.'
plans:
- name: Remitian Plans Pricing
  plan_count: 3
  slug: remitian-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Remitian Rate Limits
  slug: remitian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Remitian — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: remitian-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Remitian — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: remitian-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 11
  extends: []
  name: Remitian API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 4
  slug: remitian-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.62
  coverage:
    artifact_dirs: 33
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 19.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 71.9
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/remitian/remitian-2026-06-20T192840.png
security:
- kind: authentication
  name: Remitian Authentication
  slug: remitian-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Remitian Domain Security
  slug: remitian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: remitian-accounts-list-and-retrieve
  slug: remitian-accounts-list-and-retrieve
  url: https://artifacts.apis.io/remitian/skills/remitian-accounts-list-and-retrieve.md
- name: remitian-payments-process
  slug: remitian-payments-process
  url: https://artifacts.apis.io/remitian/skills/remitian-payments-process.md
slug: remitian
tags:
- Tax
- Payments
- Fintech
- Accounting
- Webhook
- Embedded Payments
website: https://remitian.com
---
