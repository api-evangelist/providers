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
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AgeChecker.Net Agentic Access
  operation_count: 4
  slug: agechecker-net-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.agechecker.net/v1
  baseurl_source: declared
  description: The Sessions API from AgeChecker.Net — 2 operation(s) for sessions.
  name: AgeChecker.Net Sessions API
  phrasing_intents:
  - id: get-verification-session
    intent: Check a verification session's result
    question: Has a customer's age verification gone through yet?
  - id: list-verification-sessions
    intent: List verification sessions
    question: Which age verification sessions did I run this month?
  phrasing_ops: 2
  slug: agechecker-net-sessions-api
- baseURL: https://api.agechecker.net/v1
  baseurl_source: declared
  description: The Verification API from AgeChecker.Net — 1 operation(s) for verification.
  name: AgeChecker.Net Verification API
  phrasing_intents:
  - id: verify-age
    intent: Verify a customer's age
    question: How do I check whether a customer is old enough to buy alcohol?
  phrasing_ops: 1
  slug: agechecker-net-verification-api
- baseURL: https://api.agechecker.net/v1
  baseurl_source: declared
  description: The Webhooks API from AgeChecker.Net — 1 operation(s) for webhooks.
  name: AgeChecker.Net Webhooks API
  phrasing_intents:
  - id: configure-webhook
    intent: Configure a webhook for verification results
    question: How do I get AgeChecker.Net to send verification results to my server?
  phrasing_ops: 1
  slug: agechecker-net-webhooks-api
artifact_total: 42
collections:
- collection_type: postman
  name: AgeChecker.Net Age Verification Sessions API
  slug: postman-agechecker-net-sessions-api
- collection_type: postman
  name: AgeChecker.Net Age Sessions Verification API
  slug: postman-agechecker-net-verification-api
- collection_type: postman
  name: AgeChecker.Net Age Verification Sessions Webhooks API
  slug: postman-agechecker-net-webhooks-api
- collection_type: open
  name: AgeChecker.Net Age Verification API
  slug: open-agechecker-net-age-verification
- collection_type: open
  name: AgeChecker.Net Age Verification Sessions API
  slug: open-agechecker-net-sessions-api
- collection_type: open
  name: AgeChecker.Net Age Sessions Verification API
  slug: open-agechecker-net-verification-api
- collection_type: open
  name: AgeChecker.Net Age Verification Sessions Webhooks API
  slug: open-agechecker-net-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/agechecker-net/rules/agechecker-net-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/agechecker-net-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agechecker-net/rules/agechecker-net-rules.yml
  title: ''
  type: Spectral
  url: rules/agechecker-net-rules.yml
- group: design
  href: https://artifacts.apis.io/agechecker-net/rules/agechecker-net-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/agechecker-net-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agechecker-net/json-ld/agechecker-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agechecker-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/agechecker-net/json-ld/agechecker-net-age-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agechecker-net-age-context.jsonld
- group: design
  href: https://artifacts.apis.io/agechecker-net/vocabulary/agechecker-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agechecker-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agechecker-net/data-model/agechecker-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agechecker-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/agechecker-net/errors/agechecker-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agechecker-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agechecker-net/conformance/agechecker-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agechecker-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agechecker-net/llms/agechecker-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agechecker-net-llms.txt
- group: other
  href: https://artifacts.apis.io/agechecker-net/hosts/agechecker-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agechecker-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/agechecker-net/integrations/agechecker-net-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agechecker-net-integration-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://agechecker.net/support
- group: commercial
  title: ''
  type: Pricing
  url: https://agechecker.net/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgeChecker
- group: other
  href: https://artifacts.apis.io/agechecker-net/capabilities/agechecker-net-capability-edges.yml
  title: AgeChecker.Net Business Capability Map
  type: CapabilityMap
  url: capabilities/agechecker-net-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/agechecker-net/plans/agechecker-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agechecker-net-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agechecker-net/rate-limits/agechecker-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agechecker-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agechecker-net/finops/agechecker-net-finops.yml
  title: ''
  type: FinOps
  url: finops/agechecker-net-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://agechecker.net/blog
- group: company
  title: ''
  type: Website
  url: https://agechecker.net
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/agecheckernet/overview
- group: agent
  href: https://artifacts.apis.io/agechecker-net/agentic-access/agechecker-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agechecker-net-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agechecker-net/security/agechecker-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agechecker-net-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agechecker-net/authentication/agechecker-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agechecker-net-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agechecker
- group: start
  title: ''
  type: Portal
  url: https://agechecker.net
- group: start
  title: ''
  type: GettingStarted
  url: https://agechecker.net/age-verification-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agechecker.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agechecker.net/privacy
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/agechecker-net/refs/heads/main/rules/agechecker-net-spectral-rules.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/agechecker-net/refs/heads/main/json-schema/agechecker-verification-request-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/agechecker-net/refs/heads/main/json-schema/agechecker-verification-response-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/agechecker-net/refs/heads/main/json-schema/agechecker-session-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/agechecker-net/refs/heads/main/json-ld/agechecker-verification-context.jsonld
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/agechecker-net/refs/heads/main/examples/agechecker-verification-request-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/agechecker-net/refs/heads/main/examples/agechecker-verification-response-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/agechecker-net/refs/heads/main/examples/agechecker-session-example.json
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/agechecker-net/refs/heads/main/vocabulary/agechecker-net-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://agechecker.net/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://agechecker.net/llms.txt
- group: commercial
  href: https://artifacts.apis.io/agechecker-net/terms/agechecker-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agechecker-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agechecker-net/privacy/agechecker-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agechecker-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agechecker-net/eligibility/agechecker-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agechecker-net-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agechecker-net/ai-preferences/agechecker-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agechecker-net-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agechecker-net/data-license/agechecker-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agechecker-net-data-license.yml
coverage:
  checked: '2026-12-06'
  detail: AgeChecker.Net documentation pages are JavaScript-rendered and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://agechecker.net/age-verification-api
  reason: js-rendered-docs
  state: unreadable
created: '2025-01-07'
description: AgeChecker.Net provides a comprehensive age verification API service tailored for e-commerce businesses that need to enforce age restrictions on products such as alcohol, tobacco, cannabis, and firearms. The platform offers seamless background verification for the majority of customers, while also supporting guided photo ID verification for cases where automated checks are insufficient. It includes webhook notifications, session tracking, and compliance features for regulations like COPPA and CIPA, enabling merchants to confidently sell age‑restricted goods online while maintaining legal compliance and a smooth user experience.
examples:
- key_count: 7
  name: Age Verification Session Example
  slug: age-verification-session-example
- key_count: 4
  name: Age Verification Session List Example
  slug: age-verification-session-list-example
- key_count: 12
  name: Age Verification Verification Request Example
  slug: age-verification-verification-request-example
- key_count: 6
  name: Age Verification Verification Response Example
  slug: age-verification-verification-response-example
- key_count: 5
  name: Age Verification Webhook Config Example
  slug: age-verification-webhook-config-example
finops:
- has_sources: true
  method: derived
  name: AgeChecker.Net Finops
  primary_unit: accepted verification
  service_category: ''
  slug: agechecker-net-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agechecker-net.png
json_schemas:
- name: SessionList
  property_count: 4
  slug: age-verification-session-list
- name: Session
  property_count: 7
  slug: age-verification-session
- name: VerificationRequest
  property_count: 12
  slug: age-verification-verification-request
- name: VerificationResponse
  property_count: 6
  slug: age-verification-verification-response
- name: WebhookConfig
  property_count: 5
  slug: age-verification-webhook-config
- name: SessionList
  property_count: 4
  slug: agechecker-net-session-list
- name: Session
  property_count: 7
  slug: agechecker-net-session
- name: VerificationRequest
  property_count: 12
  slug: agechecker-net-verification-request
- name: VerificationResponse
  property_count: 6
  slug: agechecker-net-verification-response
- name: WebhookConfig
  property_count: 5
  slug: agechecker-net-webhook-config
json_structures:
- name: Age Verification Session List Structure
  property_count: 4
  slug: age-verification-session-list-structure
- name: Age Verification Session Structure
  property_count: 7
  slug: age-verification-session-structure
- name: Age Verification Verification Request Structure
  property_count: 12
  slug: age-verification-verification-request-structure
- name: Age Verification Verification Response Structure
  property_count: 6
  slug: age-verification-verification-response-structure
- name: Age Verification Webhook Config Structure
  property_count: 5
  slug: age-verification-webhook-config-structure
jsonld:
- class_count: 8
  name: Agechecker Net Age Context
  property_count: 25
  slug: agechecker-net-age-context
- class_count: 6
  name: Agechecker Net Context
  property_count: 30
  slug: agechecker-net-context
layout: provider
modified: '2026-10-06'
name: AgeChecker.Net
nav: Providers
network: true
overview: 'AgeChecker.Net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Sessions API, Verification API, and Webhooks API. Tagged areas include Age Verification, Identity, Compliance, Regulatory, and E-Commerce.


  The AgeChecker.Net catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  AgeChecker.Net''s developer surface includes support, pricing, engineering blog, authentication, developer portal, getting-started guide, code examples, and 39 more developer resources.'
plans:
- name: AgeChecker.Net Plans Pricing
  plan_count: 1
  slug: agechecker-net-plans-pricing
- name: AgeChecker.Net Price Estimates
  plan_count: 0
  slug: agechecker-net-price-estimates
random_paper: 38
rate_limits:
- limit_count: 5
  name: AgeChecker.Net Rate Limits
  slug: agechecker-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AgeChecker.Net — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: agechecker-net-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: AgeChecker.Net API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: agechecker-net-rules
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: AgeChecker.Net API Rules
  rule_count: 29
  severity_counts:
    error: 14
    hint: 0
    info: 0
    warn: 15
  slug: agechecker-net-spectral-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.49
  coverage:
    artifact_dirs: 42
    catalog_earned: 80.0
    catalog_earned_first_party: 8.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 45.5
    contract_quality: 77.6
    developer_ergonomics: 50.0
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agechecker-net/agechecker-net-2026-06-20T165819.png
security:
- kind: authentication
  name: AgeChecker.Net Authentication
  slug: agechecker-net-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AgeChecker.Net Domain Security
  slug: agechecker-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agechecker-net
tags:
- Age Verification
- Identity
- Compliance
- Regulatory
- E-Commerce
website: https://agechecker.net
---
