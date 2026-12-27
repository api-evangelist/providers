---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: mobilevalidate-com Agentic Access
  operation_count: 19
  slug: mobilevalidate-com-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.mobilevalidate.com/v1
  baseurl_source: declared
  description: Balance, limits and usage of the key's account.
  name: mobilevalidate-com Account API
  phrasing_intents:
  - id: getAccount
    intent: Check my account balance and usage
    question: How much money is left on my MobileValidate key?
  - id: getLimits
    intent: Check my daily limits and spend cap
    question: What is my daily spend cap and request rate limit?
  - id: getUsage
    intent: Get usage by day or by check
    question: How many checks did my key run each day last month?
  phrasing_ops: 3
  slug: mobilevalidate-com-account-api
- baseURL: https://api.mobilevalidate.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: 'Service catalog (GET /v1/services is authoritative at run time). **Spam reputation (`number.spam`, alias `spam`).** Whether a phone number appears in spam and nuisance-call reports: telecom-regulator '
  name: mobilevalidate-com Catalog API
  phrasing_intents:
  - id: listServices
    intent: Browse phone and email checks and prices
    question: What phone and email checks are available and how much do they cost?
  phrasing_ops: 1
  slug: mobilevalidate-com-catalog-api
- baseURL: https://api.mobilevalidate.com/v1
  baseurl_source: declared
  description: Bulk checks for up to 50,000 numbers and e-mail addresses per job, with paginated results and downloads.
  name: mobilevalidate-com Jobs API
  phrasing_intents:
  - id: estimateJob
    intent: Estimate the cost of a bulk validation job
    question: How many of my numbers would be valid, invalid and duplicate before I pay for a bulk validation job?
  - id: createJob
    intent: Create a bulk validation job
    question: How do I validate up to 50,000 phone numbers and emails in one bulk job?
  - id: getJob
    intent: Get the status and cost of a job
    question: Has my bulk validation job finished yet, and how much did it cost?
  - id: cancelOrPurgeJob
    intent: Cancel a running job or delete finished results
    question: How do I stop a validation job that is still running?
  - id: listJobResults
    intent: List the results of a validation job
    question: Which of my numbers were registered on WhatsApp or Gmail?
  - id: downloadJobResults
    intent: Download a job's results as CSV or NDJSON
    question: How do I download all the validation results as a CSV file?
  phrasing_ops: 6
  slug: mobilevalidate-com-jobs-api
- baseURL: https://api.mobilevalidate.com/v1
  baseurl_source: declared
  description: Instant personal test keys for developers (no account needed).
  name: mobilevalidate-com Keys API
  phrasing_intents:
  - id: createTestKey
    intent: Get a personal test key
    question: How do I get a test key for MobileValidate without paying?
  phrasing_ops: 1
  slug: mobilevalidate-com-keys-api
- baseURL: https://api.mobilevalidate.com/v1
  baseurl_source: declared
  description: Real-time checks for up to 100 numbers and e-mail addresses per request.
  name: mobilevalidate-com Lookup API
  phrasing_intents:
  - id: createLookup
    intent: Check phone numbers and email addresses
    question: How do I verify a batch of phone numbers and email addresses in one call?
  - id: getLookup
    intent: Get the results of a lookup
    question: Where do I see the results of a lookup I started?
  phrasing_ops: 2
  slug: mobilevalidate-com-lookup-api
- baseURL: https://api.mobilevalidate.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Service health.
  name: mobilevalidate-com System API
  phrasing_intents:
  - id: getHealth
    intent: Check that the API is up
    question: Is the MobileValidate API up and reachable?
  phrasing_ops: 1
  slug: mobilevalidate-com-system-api
- baseURL: https://api.mobilevalidate.com/v1
  baseurl_source: declared
  description: Signed notifications (Standard Webhooks) when lookups and jobs finish. See the `webhooks` section for the event payloads and https://mobilevalidate.com/docs/webhooks for signature verification.
  name: mobilevalidate-com Webhooks API
  phrasing_intents:
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints does my account have?
  - id: createWebhookEndpoint
    intent: Register a webhook endpoint
    question: How do I send webhook events to my own server?
  - id: updateWebhookEndpoint
    intent: Change a webhook endpoint's URL or events
    question: Can I change the URL a webhook endpoint posts to?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop webhook events going to a URL?
  - id: testWebhookEndpoint
    intent: Send a test event to a webhook endpoint
    question: How do I check my webhook signature code works?
  phrasing_ops: 5
  slug: mobilevalidate-com-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Mobilevalidate Com Webhooks
  slug: mobilevalidate-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mobilevalidate-com/capabilities/mobilevalidate-com-capability-edges.yml
  title: mobilevalidate-com Business Capability Map
  type: CapabilityMap
  url: capabilities/mobilevalidate-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mobilevalidate-com/agentic-access/mobilevalidate-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mobilevalidate-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mobilevalidate-com/rules/mobilevalidate-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mobilevalidate-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mobilevalidate-com/json-ld/mobilevalidate-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mobilevalidate-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mobilevalidate-com/vocabulary/mobilevalidate-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mobilevalidate-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mobilevalidate-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mobilevalidate-com/asyncapi/mobilevalidate-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mobilevalidate-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mobilevalidate-com/data-model/mobilevalidate-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mobilevalidate-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/mobilevalidate-com/cli/mobilevalidate-com-cli.yml
  title: ''
  type: CLI
  url: cli/mobilevalidate-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/mobilevalidate-com/changelog/mobilevalidate-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mobilevalidate-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/mobilevalidate-com/conventions/mobilevalidate-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mobilevalidate-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mobilevalidate-com/conventions/mobilevalidate-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mobilevalidate-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://mobilevalidate.com/trust
- group: auth
  href: https://artifacts.apis.io/mobilevalidate-com/authentication/mobilevalidate-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mobilevalidate-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://mobilevalidate.com/docs/versioning.md
- group: design
  href: https://artifacts.apis.io/mobilevalidate-com/lifecycle/mobilevalidate-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mobilevalidate-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mobilevalidate-com/errors/mobilevalidate-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mobilevalidate-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mobilevalidate-com/conformance/mobilevalidate-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mobilevalidate-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mobilevalidate-com/llms/mobilevalidate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobilevalidate-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mobilevalidate-com/well-known/mobilevalidate-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobilevalidate-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mobilevalidate-com/well-known/mobilevalidate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mobilevalidate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mobilevalidate-com/hosts/mobilevalidate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mobilevalidate-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mobilevalidate-com/vendors/mobilevalidate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mobilevalidate-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://mobilevalidate.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mobilevalidate.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://mobilevalidate.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mobilevalidate.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://app.mobilevalidate.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mobilevalidate.com/blog/category/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://mobilevalidate.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://mobilevalidate.com/blog
- group: auth
  href: https://artifacts.apis.io/mobilevalidate-com/security/mobilevalidate-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mobilevalidate-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mobilevalidate-com/security/mobilevalidate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobilevalidate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mobilevalidate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mobilevalidate.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mobilevalidate.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mobilevalidate.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://mobilevalidate.com/docs
- group: operate
  title: ''
  type: Support
  url: https://mobilevalidate.com/contact
- group: commercial
  href: https://artifacts.apis.io/mobilevalidate-com/terms/mobilevalidate-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mobilevalidate-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mobilevalidate-com/privacy/mobilevalidate-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mobilevalidate-com-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/mobilevalidate-com/deprecation/mobilevalidate-com-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/mobilevalidate-com-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/mobilevalidate-com/eligibility/mobilevalidate-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mobilevalidate-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mobilevalidate-com/ai-preferences/mobilevalidate-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mobilevalidate-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mobilevalidate-com/data-license/mobilevalidate-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mobilevalidate-com-data-license.yml
created: '2026-10-30'
description: MobileValidate provides a comprehensive phone and email verification API designed to help businesses prevent fraud, improve deliverability, and enhance user onboarding. The service offers carrier lookups, HLR checks, spam reputation, MNP data, and email mailbox existence verification, supporting integration with messaging apps and consumer platforms.
image: https://mobilevalidate.com/media/og/know-before-you-send-light.jpg
json_schemas:
- name: Estimate
  property_count: 14
  slug: mobilevalidate-com-estimate
- name: JobInput
  property_count: 8
  slug: mobilevalidate-com-job-input
- name: Job
  property_count: 14
  slug: mobilevalidate-com-job
- name: LookupRequest
  property_count: 9
  slug: mobilevalidate-com-lookup-request
- name: Money
  property_count: 2
  slug: mobilevalidate-com-money
- name: ResultItem
  property_count: 11
  slug: mobilevalidate-com-result-item
- name: Service
  property_count: 20
  slug: mobilevalidate-com-service
- name: WebhookEndpoint
  property_count: 7
  slug: mobilevalidate-com-webhook-endpoint
- name: WebhookEvent
  property_count: 0
  slug: mobilevalidate-com-webhook-event
jsonld:
- class_count: 19
  name: Mobilevalidate Com Context
  property_count: 98
  slug: mobilevalidate-com-context
layout: provider
modified: '2026-10-30'
name: mobilevalidate-com
nav: Providers
network: true
overview: 'mobilevalidate-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Catalog API, Jobs API, and 4 more. Tagged areas include Fraud Prevention, Phone Validation, Email Verification, API Service, and Telecommunications.


  The mobilevalidate-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  mobilevalidate-com''s developer surface includes CLI, changelog, authentication, engineering blog, documentation, API reference, pricing, and 38 more developer resources.'
plans:
- name: mobilevalidate-com Plans Pricing
  plan_count: 0
  slug: mobilevalidate-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: mobilevalidate-com API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 1
  slug: mobilevalidate-com-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.53
  coverage:
    artifact_dirs: 39
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 66.9
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mobilevalidate-com/mobilevalidate-com-2026-11-03T135717.png
security:
- kind: authentication
  name: mobilevalidate-com Authentication
  slug: mobilevalidate-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mobilevalidate-com Domain Security
  slug: mobilevalidate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: mobilevalidate-com Vulnerability Disclosure
  slug: mobilevalidate-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: mobilevalidate-com-bulk-job-workflow
  slug: mobilevalidate-com-bulk-job-workflow
  url: https://artifacts.apis.io/mobilevalidate-com/skills/mobilevalidate-com-bulk-job-workflow.md
- name: mobilevalidate-com-manage-webhook-endpoints
  slug: mobilevalidate-com-manage-webhook-endpoints
  url: https://artifacts.apis.io/mobilevalidate-com/skills/mobilevalidate-com-manage-webhook-endpoints.md
slug: mobilevalidate-com
tags:
- Fraud Prevention
- Phone Validation
- Email Verification
- API Service
- Telecommunications
website: https://mobilevalidate.com/
---
