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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.gengo.com/v2
  baseurl_source: declared
  description: Account information, stats, balance and preferred translators.
  name: Gengo Account API
  phrasing_intents:
  - id: getAccountStats
    intent: Get account usage stats
    question: How many orders has my account placed?
  - id: getAccountMe
    intent: Get my account details
    question: What email is on my account?
  - id: getAccountBalance
    intent: Check my account balance
    question: How many credits are left on my account?
  - id: getPreferredTranslators
    intent: List my preferred translators
    question: Which translators do I have on my preferred list?
  phrasing_ops: 4
  slug: gengo-account-api
- baseURL: https://api.gengo.com/v2
  baseurl_source: declared
  description: Manage translation glossaries.
  name: Gengo Glossary API
  phrasing_intents:
  - id: getGlossaries
    intent: List my glossaries
    question: Which glossaries have I saved for repeated terms?
  - id: getGlossary
    intent: Get one glossary
    question: How do I look up a single glossary by its ID?
  phrasing_ops: 2
  slug: gengo-glossary-api
- baseURL: https://api.gengo.com/v2
  baseurl_source: declared
  description: Operations on a single translation job.
  name: Gengo Job API
  phrasing_intents:
  - id: getJob
    intent: Get a translation job
    question: How do I check the status of a translation job?
  - id: updateJob
    intent: Approve, reject or revise a translation job
    question: How do I accept a translator's completed translation?
  - id: cancelJob
    intent: Cancel a translation job
    question: How do I cancel a translation job I no longer need?
  - id: getJobRevisions
    intent: List a job's revisions
    question: What revisions have been made to a translation job?
  - id: getJobRevision
    intent: Get one revision of a job
    question: How do I read a specific revision of a translation job?
  - id: getJobFeedback
    intent: Get feedback submitted on a job
    question: What feedback have I given on a translation job?
  - id: getJobComments
    intent: Get the comment thread on a job
    question: How do I read the comments on a translation job?
  - id: postJobComment
    intent: Comment on a translation job
    question: How do I leave a comment on a translation job?
  phrasing_ops: 8
  slug: gengo-job-api
- baseURL: https://api.gengo.com/v2
  baseurl_source: declared
  description: Submit and manage groups of translation jobs.
  name: Gengo Jobs API
  phrasing_intents:
  - id: postJobs
    intent: Submit translation jobs
    question: How do I submit a translation job to Gengo?
  - id: getJobs
    intent: List translation jobs
    question: What translation jobs have I submitted recently?
  - id: updateJobs
    intent: Update a group of translation jobs
    question: How do I change the status of several translation jobs at once?
  - id: getJobsByIds
    intent: Get translation jobs by id
    question: How do I fetch specific translation jobs by their ids?
  phrasing_ops: 4
  slug: gengo-jobs-api
- baseURL: https://api.gengo.com/v2
  baseurl_source: declared
  description: Operations on an order (a group of jobs submitted together).
  name: Gengo Order API
  phrasing_intents:
  - id: getOrder
    intent: Get a translation order
    question: What is the status of a translation order I submitted?
  - id: cancelOrder
    intent: Cancel a translation order
    question: Can I cancel a translation order before the translators start?
  - id: getOrderComments
    intent: Read comments on a translation order
    question: What comments have been left on a translation order?
  - id: postOrderComment
    intent: Comment on a translation order
    question: Can I leave a comment on a translation order?
  phrasing_ops: 4
  slug: gengo-order-api
- baseURL: https://api.gengo.com/v2
  baseurl_source: declared
  description: Language pairs, supported languages, quotes and unit counts.
  name: Gengo Service API
  phrasing_intents:
  - id: getServiceLanguagePairs
    intent: List supported language pairs and prices
    question: Which language pairs can I order a translation for?
  - id: getServiceLanguages
    intent: List supported languages
    question: What languages does Gengo support for translation?
  - id: postServiceQuote
    intent: Quote credits needed to translate text
    question: How many credits will a given text take to translate?
  - id: postServiceQuoteFile
    intent: Quote credits for a file to translate
    question: How many credits does a file translation cost?
  - id: getServiceUnitCount
    intent: Count units in text for a language pair
    question: How many units are in a given text for a language pair?
  phrasing_ops: 5
  slug: gengo-service-api
artifact_total: 20
asyncapis:
- description: ''
  name: Gengo Callbacks Webhooks
  slug: gengo-callbacks-webhooks
collections:
- collection_type: open
  name: Gengo Account API
  slug: open-gengo-account-api
- collection_type: open
  name: Gengo Account Glossary API
  slug: open-gengo-glossary-api
- collection_type: open
  name: Gengo Account Job API
  slug: open-gengo-job-api
- collection_type: open
  name: Gengo Account Jobs API
  slug: open-gengo-jobs-api
- collection_type: open
  name: Gengo Account Order API
  slug: open-gengo-order-api
- collection_type: open
  name: Gengo Account Service API
  slug: open-gengo-service-api
common:
- group: commercial
  href: https://artifacts.apis.io/gengo/plans/gengo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gengo-plans-pricing.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gengo.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.gengo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.gengo.com/v2/api_methods/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.gengo.com/v2/first_steps/
- group: operate
  title: ''
  type: Support
  url: https://support.gengo.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://gengo.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gengo
- group: commercial
  title: ''
  type: Pricing
  url: https://gengo.com/pricing-languages/
- group: start
  title: ''
  type: SignUp
  url: https://gengo.com/auth/form/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gengo.com/terms-of-service/
- group: docs
  href: https://artifacts.apis.io/gengo/openapi/_original/gengo-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/gengo-openapi.yml
- group: auth
  href: https://artifacts.apis.io/gengo/authentication/gengo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gengo-authentication.yml
- group: build
  href: https://artifacts.apis.io/gengo/packages/gengo-packages.yml
  title: ''
  type: Packages
  url: packages/gengo-packages.yml
- group: build
  href: https://artifacts.apis.io/gengo/packages/gengo-packages.yml
  title: ''
  type: SDKs
  url: packages/gengo-packages.yml
- group: agent
  href: https://artifacts.apis.io/gengo/mcp/gengo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gengo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gengo/llms/gengo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gengo-llms.txt
- group: other
  href: https://artifacts.apis.io/gengo/overlays/gengo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gengo-overlay.yaml
- group: design
  href: https://artifacts.apis.io/gengo/conformance/gengo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gengo-conformance.yml
- group: design
  href: https://artifacts.apis.io/gengo/errors/gengo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gengo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gengo/lifecycle/gengo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gengo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gengo/conventions/gengo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gengo-conventions.yml
- group: design
  href: https://artifacts.apis.io/gengo/data-model/gengo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gengo-data-model.yml
- group: start
  href: https://artifacts.apis.io/gengo/sandbox/gengo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gengo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/gengo/asyncapi/gengo-callbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gengo-callbacks-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/gengo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/gengo/security/gengo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gengo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gengo.com
- group: commercial
  href: https://artifacts.apis.io/gengo/terms/gengo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gengo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gengo/eligibility/gengo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gengo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gengo/ai-preferences/gengo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gengo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gengo/data-license/gengo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gengo-data-license.yml
created: '2026-07-17'
description: 'Gengo is a people-powered translation platform that delivers fast, affordable, high-quality human translation in every major language through a global network of thousands of certified translators. The Gengo API (v2) lets developers order translation programmatically: submit text or file jobs, group them into orders, run cost quotes, look up supported language pairs and tiers, manage glossaries, retrieve completed translations and revisions, exchange comments with translators, and receive job-status updates through per-job callback URLs. Authentication uses a public API key plus an HMAC-SHA1 request signature, with a full sandbox for testing. Gengo was surfaced as a portfolio company of 500 Global and Point Nine and enriched into the API Evangelist network.'
finops:
- has_sources: true
  method: derived
  name: Gengo Finops
  primary_unit: word
  service_category: ''
  slug: gengo-finops
  template: false
image: https://gengo.com/wp-content/themes/gengo_theme/images/common/apple-touch-icon-precomposed.png
layout: provider
modified: '2026-07-19'
name: Gengo
nav: Providers
network: true
overview: 'Gengo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Glossary API, Job API, and 3 more. Tagged areas include Company, Translation, Localization, Human Translation, and Language Services.


  The Gengo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gengo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 25 more developer resources.'
plans:
- name: Gengo Plans Pricing
  plan_count: 3
  slug: gengo-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Gengo API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: gengo-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.7
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 52.1
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 51.7
  provenance:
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gengo/gengo-2026-07-25T215611.png
security:
- kind: authentication
  name: Gengo Authentication
  slug: gengo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gengo Domain Security
  slug: gengo-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Monitor and manage Gengo translation jobs
  slug: gengo-manage-jobs
  url: https://artifacts.apis.io/gengo/skills/gengo-manage-jobs.md
- name: Order human translation with Gengo
  slug: gengo-order-translation
  url: https://artifacts.apis.io/gengo/skills/gengo-order-translation.md
slug: gengo
tags:
- Company
- Translation
- Localization
- Human Translation
- Language Services
- Internationalization
- Content
- Text
website: https://gengo.com
---
