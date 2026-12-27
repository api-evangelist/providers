---
access_model:
  confidence: high
  label: Usage-based · Self-serve signup · First 10 requests each month free
  onboarding: self-serve
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Bot Butcher Agentic Access
  operation_count: 2
  slug: bot-butcher-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.botbutcher.com
  baseurl_source: declared
  description: Submit contact form data to Bot Butcher and receive a JSON classification result indicating whether the message is spam or legitimate. The AI model classifies each message within the context of your s
  name: Bot Butcher Classification API
  slug: bot-butcher-classification-api
artifact_total: 12
collections:
- collection_type: open
  name: Bot Butcher Classification API
  slug: open-bot-butcher-classification-api
- collection_type: open
  name: Bot Butcher Classification API
  slug: open-bot-butcher
common:
- group: commercial
  href: https://artifacts.apis.io/bot-butcher/finops/bot-butcher-finops.yml
  title: ''
  type: FinOps
  url: finops/bot-butcher-finops.yml
- group: company
  title: ''
  type: Website
  url: https://botbutcher.com/
- group: docs
  title: ''
  type: Documentation
  url: https://botbutcher.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://botbutcher.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://botbutcher.com/get-started
- group: start
  title: ''
  type: SignUp
  url: https://botbutcher.com/get-started
- group: start
  title: ''
  type: Login
  url: https://botbutcher.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://botbutcher.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://botbutcher.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://botbutcher.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://god.postman.co/run-collection/24192121-47f4e172-5026-4788-b752-cbbc5488a03e
- group: agent
  href: https://artifacts.apis.io/bot-butcher/agentic-access/bot-butcher-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bot-butcher-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bot-butcher/security/bot-butcher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bot-butcher-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bot-butcher/authentication/bot-butcher-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bot-butcher-authentication.yml
- group: design
  href: https://artifacts.apis.io/bot-butcher/conventions/bot-butcher-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bot-butcher-conventions.yml
- group: design
  href: https://artifacts.apis.io/bot-butcher/errors/bot-butcher-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bot-butcher-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bot-butcher/lifecycle/bot-butcher-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bot-butcher-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bot-butcher/conformance/bot-butcher-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bot-butcher-conformance.yml
- group: design
  href: https://artifacts.apis.io/bot-butcher/data-model/bot-butcher-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bot-butcher-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/bot-butcher/plans/bot-butcher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bot-butcher-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bot-butcher/rate-limits/bot-butcher-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bot-butcher-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/bot-butcher/llms/bot-butcher-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bot-butcher-llms.txt
- group: agent
  href: https://artifacts.apis.io/bot-butcher/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/bot-butcher/privacy/bot-butcher-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bot-butcher-privacy-policy.yml
created: '2025-01-07'
description: Bot Butcher is an AI-powered spam detection API that uses a fine-tuned large language model to classify contact form submissions as spam or legitimate messages. The service analyzes messages within the context of what each website is about, providing context-aware classification with 99% reported accuracy against the provider's own human-graded benchmark. It supports multi-tenant architectures and is designed for enterprise scalability across vertical SaaS and website builder platforms. The API has two operations — classify a message, retrieve a message by id — authenticated with a per-form x-api-key header, and is sold on a single usage-based plan whose first ten requests each month are free. Bot Butcher is operated by Hillside Lab Inc, a Delaware corporation based in Pasadena, California.
finops:
- has_sources: false
  method: generated
  name: Bot Butcher Finops
  primary_unit: request
  service_category: API
  slug: bot-butcher-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bot-butcher.png
layout: provider
modified: '2026-09-04'
name: Bot Butcher
nav: Providers
network: true
overview: 'Bot Butcher publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Classification API. Tagged areas include Bots, Spam Detection, Contact Forms, AI Classification, and Security.


  The Bot Butcher catalog on APIs.io includes 1 Spectral governance ruleset.


  Bot Butcher''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, authentication, and 18 more developer resources.'
plans:
- name: Bot Butcher Plans Pricing
  plan_count: 1
  slug: bot-butcher-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Bot Butcher Rate Limits
  slug: bot-butcher-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Bot Butcher API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: bot-butcher-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.15
  coverage:
    artifact_dirs: 25
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 16.9
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bot-butcher/bot-butcher-2026-06-20T173615.png
security:
- kind: authentication
  name: Bot Butcher Authentication
  slug: bot-butcher-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bot Butcher Domain Security
  slug: bot-butcher-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: classify-contact-form-submission
  slug: bot-butcher-classify-contact-form-submission
  url: https://artifacts.apis.io/bot-butcher/skills/bot-butcher-classify-contact-form-submission.md
- name: get-classified-message
  slug: bot-butcher-get-classified-message
  url: https://artifacts.apis.io/bot-butcher/skills/bot-butcher-get-classified-message.md
slug: bot-butcher
tags:
- Bots
- Spam Detection
- Contact Forms
- AI Classification
- Security
website: https://botbutcher.com/
---
