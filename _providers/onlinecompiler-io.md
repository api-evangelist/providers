---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: onlinecompiler-io Agentic Access
  operation_count: 8
  slug: onlinecompiler-io-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- description: Run and judge code in 46 languages via HTTP endpoints. Supports sync and async execution, test cases, and language selection.
  name: Code Execution API
  slug: code-execution-api
- baseURL: https://api.onlinecompiler.io
  baseurl_source: declared
  description: Usage and stored files of the calling key's account.
  name: onlinecompiler-io Account API
  phrasing_intents:
  - id: getUsage
    intent: See my account's runs and limits
    question: How many runs has my API key used this month?
  - id: downloadFile
    intent: Download a stored output file
    question: How do I download the output file a run stored?
  phrasing_ops: 2
  slug: onlinecompiler-io-account-api
- baseURL: https://api.onlinecompiler.io
  baseurl_source: declared
  description: Run one program against many tests and score it.
  name: onlinecompiler-io Judge API
  phrasing_intents:
  - id: runTests
    intent: Run a program against test cases and score it
    question: How do I run a student's program against a list of test cases and get a score?
  phrasing_ops: 1
  slug: onlinecompiler-io-judge-api
- baseURL: https://api.onlinecompiler.io
  baseurl_source: declared
  conformant_ops: 2
  description: Compilers, limits and health. No API key needed.
  name: onlinecompiler-io Reference API
  phrasing_intents:
  - id: listCompilers
    intent: List the compilers available for code runs
    question: Which compiler ids can I pass to the run endpoint?
  - id: getLimits
    intent: Get the execution limits for code runs
    question: What is the maximum file size I can submit for a run?
  - id: getHealth
    intent: Check whether code runs are currently working
    question: Is the sandbox currently accepting runs right now?
  phrasing_ops: 3
  slug: onlinecompiler-io-reference-api
- baseURL: https://api.onlinecompiler.io
  baseurl_source: declared
  description: Run one program.
  name: onlinecompiler-io Run API
  phrasing_intents:
  - id: runCodeSync
    intent: Run code and wait for the result
    question: How do I run a program and wait for its output in a sandbox?
  - id: runCodeAsync
    intent: Queue a run and get the result by callback
    question: Can I queue a run and get the result sent to a callback URL later?
  phrasing_ops: 2
  slug: onlinecompiler-io-run-api
artifact_total: 15
asyncapis:
- description: ''
  name: Onlinecompiler Io Webhooks
  slug: onlinecompiler-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/onlinecompiler-io/agentic-access/onlinecompiler-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onlinecompiler-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/onlinecompiler-io/rate-limits/onlinecompiler-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onlinecompiler-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/onlinecompiler-io/plans/onlinecompiler-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onlinecompiler-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onlinecompiler-io/rules/onlinecompiler-io-rules.yml
  title: ''
  type: Spectral
  url: rules/onlinecompiler-io-rules.yml
- group: design
  href: https://artifacts.apis.io/onlinecompiler-io/json-ld/onlinecompiler-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onlinecompiler-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/onlinecompiler-io/vocabulary/onlinecompiler-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onlinecompiler-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/onlinecompiler-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onlinecompiler-io/asyncapi/onlinecompiler-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/onlinecompiler-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/onlinecompiler-io/data-model/onlinecompiler-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onlinecompiler-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://onlinecompiler.io/security
- group: auth
  href: https://artifacts.apis.io/onlinecompiler-io/authentication/onlinecompiler-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onlinecompiler-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/onlinecompiler-io/errors/onlinecompiler-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onlinecompiler-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onlinecompiler-io/conformance/onlinecompiler-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onlinecompiler-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onlinecompiler-io/llms/onlinecompiler-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onlinecompiler-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/onlinecompiler-io/well-known/onlinecompiler-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onlinecompiler-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/onlinecompiler-io/hosts/onlinecompiler-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onlinecompiler-io-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://onlinecompiler.io/security
- group: start
  title: ''
  type: Login
  url: https://api.onlinecompiler.io/login/?next=/
- group: docs
  title: ''
  type: APIReference
  url: https://onlinecompiler.io/changelog
- group: auth
  href: https://artifacts.apis.io/onlinecompiler-io/security/onlinecompiler-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onlinecompiler-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/onlinecompiler-io/security/onlinecompiler-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onlinecompiler-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onlinecompiler.io/
- group: commercial
  href: https://artifacts.apis.io/onlinecompiler-io/terms/onlinecompiler-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onlinecompiler-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onlinecompiler-io/privacy/onlinecompiler-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onlinecompiler-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onlinecompiler-io/eligibility/onlinecompiler-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onlinecompiler-io-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://onlinecompiler.io/openapi.json
  - status: null
    url: https://api.onlinecompiler.io/openapi.json
  - status: 401
    url: https://api.onlinecompiler.io/mcp
  - status: 200
    url: https://onlinecompiler.io/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: OnlineCompiler.io provides a Code Execution API that allows developers to run and judge code in 46 programming languages via a simple HTTP interface. The service offers a free tier with up to 100,000 runs per month and commercial plans, supports sandboxed execution, and includes features like test case evaluation, language selection, and result metrics. It targets developers building online judges, coding education platforms, assessments, and AI agents.
finops:
- has_sources: true
  method: derived
  name: onlinecompiler-io Finops
  primary_unit: seat
  service_category: ''
  slug: onlinecompiler-io-finops
  template: false
image: https://onlinecompiler.io/og.png
jsonld:
- class_count: 20
  name: Onlinecompiler Io Context
  property_count: 64
  slug: onlinecompiler-io-context
layout: provider
modified: '2026-10-30'
name: onlinecompiler-io
nav: Providers
network: true
overview: 'onlinecompiler-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Judge API, Reference API, and 2 more. Tagged areas include Company, Code Execution, Developer Tools, Education, and Artificial Intelligence.


  The onlinecompiler-io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  onlinecompiler-io''s developer surface includes authentication, API reference, and 23 more developer resources.'
plans:
- name: onlinecompiler-io Plans Pricing
  plan_count: 5
  slug: onlinecompiler-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: onlinecompiler-io Rate Limits
  slug: onlinecompiler-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: onlinecompiler-io API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: onlinecompiler-io-rules
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 18.4
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.87
  coverage:
    artifact_dirs: 32
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/onlinecompiler-io/onlinecompiler-io-2026-11-03T140605.png
security:
- kind: authentication
  name: onlinecompiler-io Authentication
  slug: onlinecompiler-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: onlinecompiler-io Domain Security
  slug: onlinecompiler-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: onlinecompiler-io Trust Center
  slug: onlinecompiler-io-trust-center
  summary_line: trust center published
slug: onlinecompiler-io
tags:
- Company
- Code Execution
- Developer Tools
- Education
- Artificial Intelligence
website: https://onlinecompiler.io/
---
