---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: jid-com Agentic Access
  operation_count: 15
  slug: jid-com-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://jid.com
  baseurl_source: declared
  description: Change monitoring with signed webhooks
  name: jid-com Monitors API
  phrasing_intents:
  - id: listMonitors
    intent: List my file change monitors
    question: Which files am I currently watching for changes?
  - id: createMonitor
    intent: Watch a file for changes
    question: How do I get notified when a file changes?
  - id: deleteMonitor
    intent: Delete a file change monitor
    question: How do I stop watching a file for changes?
  phrasing_ops: 3
  slug: jid-com-monitors-api
- baseURL: https://jid.com
  baseurl_source: declared
  description: B2B lead and counterparty qualification
  name: jid-com Qualify API
  phrasing_intents:
  - id: recordOutcome
    intent: Record a qualification outcome
    question: How do I report whether a business lead was legit or a scam?
  - id: getResults
    intent: Read qualification results
    question: What was the outcome of the qualifications my key ran?
  - id: qualifyCounterparty
    intent: Qualify a business lead
    question: How do I check whether a business lead is real and licensed?
  phrasing_ops: 3
  slug: jid-com-qualify-api
- baseURL: https://jid.com
  baseurl_source: declared
  description: 'Engage or not: a fast, deterministic answer for a lead, sender, vendor or website'
  name: jid-com Screen API
  phrasing_intents:
  - id: screenGet
    intent: Check a business before engaging (query)
    question: Can I check a company's license and sanctions status with just its domain, using query parameters?
  - id: screen
    intent: Should you engage? (POST)
    question: Is a business licensed and not sanctioned before I pay or sign with it?
  - id: emailCheck
    intent: Verify an email sender's authenticity
    question: Does the From address of an email really belong to the sender?
  phrasing_ops: 3
  slug: jid-com-screen-api
- baseURL: https://jid.com
  baseurl_source: declared
  description: The search API from jid-com — 1 operation(s) for search.
  name: jid-com Search API
  phrasing_intents:
  - id: searchBusinesses
    intent: Resolve a business name or registry number
    question: How do I find a company's file by its name or FEI?
  phrasing_ops: 1
  slug: jid-com-search-api
- baseURL: https://jid.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Signal API from jid-com — 1 operation(s) for signal.
  name: jid-com Signal API
  phrasing_intents:
  - id: signal
    intent: Get a location signal for the visitor
    question: How does Jid get the visitor's location for a signed token?
  phrasing_ops: 1
  slug: jid-com-signal-api
- baseURL: https://jid.com
  baseurl_source: declared
  conformant_ops: 0
  description: Decisions, files and receipts
  name: jid-com Verify API
  phrasing_intents:
  - id: verifyBusiness
    intent: Check a business before acting
    question: Is this business licensed for the activity I want to do?
  - id: getBusinessFile
    intent: Get a business's full file
    question: What does the full file of a business include?
  - id: getReceipt
    intent: Read a signed verification receipt
    question: Can I read a verification receipt without a check?
  - id: listActivities
    intent: List the decision rules
    question: What are the requirements for each activity?
  phrasing_ops: 4
  slug: jid-com-verify-api
artifact_total: 23
asyncapis:
- description: ''
  name: Jid Com Webhooks
  slug: jid-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/jid-com/capabilities/jid-com-capability-edges.yml
  title: jid-com Business Capability Map
  type: CapabilityMap
  url: capabilities/jid-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jid-com/agentic-access/jid-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jid-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jid-com/rate-limits/jid-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jid-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jid-com/plans/jid-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jid-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jid-com/rules/jid-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jid-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jid-com/json-ld/jid-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jid-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jid-com/vocabulary/jid-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jid-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jid-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jid-com/asyncapi/jid-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jid-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/jid-com/data-model/jid-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jid-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/jid-com/changelog/jid-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jid-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://jid.com/security
- group: auth
  href: https://artifacts.apis.io/jid-com/authentication/jid-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jid-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/jid-com/errors/jid-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jid-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jid-com/conformance/jid-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jid-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jid-com/llms/jid-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jid-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jid-com/hosts/jid-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jid-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jid-com/vendors/jid-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jid-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jid.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://jid.com/status
- group: auth
  title: ''
  type: Security
  url: https://jid.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://jid.com/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://jid.com/changelog
- group: auth
  href: https://artifacts.apis.io/jid-com/security/jid-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jid-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jid-com/security/jid-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jid-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jid-com/security/jid-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jid-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jid.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jid.com/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://jid.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://jid.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://jid.com/solutions/procurement-agents
- group: commercial
  title: ''
  type: Pricing
  url: https://jid.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://jid.com/account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jid.com/privacy
- group: commercial
  href: https://artifacts.apis.io/jid-com/terms/jid-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jid-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jid-com/privacy/jid-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jid-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jid-com/eligibility/jid-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jid-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jid-com/ai-preferences/jid-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jid-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jid-com/data-license/jid-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jid-com-data-license.yml
created: '2026-10-30'
description: Jid provides a public trust API for AI agents, allowing them to verify whether a business is authorized, active, licensed, and not sanctioned before performing transactions. The service aggregates cited public registry data to produce a decision with reasons and a signed receipt, supporting compliance, risk management, and automated decision-making. It offers free access with generous limits, detailed privacy policies, and transparent terms, and is operated by QEIP LLC, a Silicon Valley Ventures company.
finops:
- has_sources: true
  method: derived
  name: jid-com Finops
  primary_unit: ''
  service_category: ''
  slug: jid-com-finops
  template: true
image: https://jid.com/opengraph-image?2fd2615791c4a3b9
json_schemas:
- name: Qualification
  property_count: 25
  slug: jid-com-qualification
- name: Receipt
  property_count: 5
  slug: jid-com-receipt
- name: ScreenResult
  property_count: 21
  slug: jid-com-screen-result
- name: SearchResponse
  property_count: 3
  slug: jid-com-search-response
- name: VerifyResponse
  property_count: 12
  slug: jid-com-verify-response
jsonld:
- class_count: 15
  name: Jid Com Context
  property_count: 113
  slug: jid-com-context
layout: provider
modified: '2026-10-30'
name: jid-com
nav: Providers
network: true
overview: 'jid-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Monitors API, Qualify API, Screen API, and 3 more. Tagged areas include Trust, Artificial Intelligence, Compliance, Data, and Verification.


  The jid-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  jid-com''s developer surface includes changelog, authentication, sandbox, documentation, API reference, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: jid-com Plans Pricing
  plan_count: 1
  slug: jid-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 6
  name: jid-com Rate Limits
  slug: jid-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: jid-com API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: jid-com-rules
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.57
  coverage:
    artifact_dirs: 43
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 62.1
    discoverability: 73.2
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jid-com/jid-com-2026-11-03T134142.png
security:
- kind: authentication
  name: jid-com Authentication
  slug: jid-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: jid-com Domain Security
  slug: jid-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: jid-com Vulnerability Disclosure
  slug: jid-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: jid-com Trust Center
  slug: jid-com-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 1
skills:
- name: search-businesses
  slug: jid-com-search-businesses
  url: https://artifacts.apis.io/jid-com/skills/jid-com-search-businesses.md
slug: jid-com
tags:
- Trust
- Artificial Intelligence
- Compliance
- Data
- Verification
website: https://jid.com/
---
