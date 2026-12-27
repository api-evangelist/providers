---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: ticexplorer-com Agentic Access
  operation_count: 21
  slug: ticexplorer-com-agentic-access
  summary_line: 21 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.ticexplorer.com
  baseurl_source: declared
  description: API key management (admin scope).
  name: ticexplorer-com Admin API
  phrasing_intents:
  - id: whoami
    intent: Check the current API key and scopes
    question: Which scopes does my current API key have?
  - id: list_api_keys
    intent: List all API keys
    question: Which API keys have been issued?
  - id: create_api_key
    intent: Create an API key
    question: How do I mint a new API key for a service?
  - id: revoke_api_key
    intent: Revoke an API key
    question: How do I disable an API key that leaked?
  phrasing_ops: 4
  slug: ticexplorer-com-admin-api
- baseURL: https://api.ticexplorer.com
  baseurl_source: declared
  description: 'Market analytics: rate distributions per insurer across all providers in an area (scoped, just-in-time, async jobs).'
  name: ticexplorer-com Analytics API
  phrasing_intents:
  - id: estimate_market_analysis
    intent: Estimate the cost and time of a market analysis
    question: How many files and how long would a price analysis of several CPT codes in a zip code take?
  - id: start_market_analysis
    intent: Start a market analysis
    question: How do I kick off a price analysis for a zip code and several insurers?
  - id: list_market_analyses
    intent: List my market analyses
    question: Which price analyses have I run on this account?
  - id: get_market_analysis
    intent: Check a market analysis's progress
    question: Has my price analysis finished yet?
  - id: cancel_market_analysis
    intent: Cancel a market analysis
    question: How do I stop a price analysis I started?
  - id: export_market_analysis
    intent: Export a market analysis's rate rows
    question: Can I download every rate row from a price analysis?
  phrasing_ops: 6
  slug: ticexplorer-com-analytics-api
- baseURL: https://api.ticexplorer.com
  baseurl_source: declared
  description: Price or reconcile a whole visit / bill.
  name: ticexplorer-com Claims API
  phrasing_intents:
  - id: price_claim
    intent: Price or reconcile a claim
    question: How much would a patient owe for a visit under their plan at a clinic?
  phrasing_ops: 1
  slug: ticexplorer-com-claims-api
- baseURL: https://api.ticexplorer.com
  baseurl_source: declared
  description: Services in words → billing codes + code facts.
  name: ticexplorer-com Codes API
  phrasing_intents:
  - id: find_codes
    intent: Find billing codes for a service
    question: What CPT or HCPCS code covers a given procedure?
  phrasing_ops: 1
  slug: ticexplorer-com-codes-api
- baseURL: https://api.ticexplorer.com
  baseurl_source: declared
  description: Domain guide and Arazzo workflows (no auth).
  name: ticexplorer-com Guide API
  phrasing_intents:
  - id: guide_index
    intent: List the price guide topics
    question: What topics does the price guide cover?
  - id: guide_topic
    intent: Read a guide topic
    question: What do the allowed, billed and patient share charges mean?
  - id: list_workflows
    intent: List Arazzo workflows
    question: What Arazzo workflows are available?
  - id: get_workflow
    intent: Read a workflow
    question: Can I see the step-by-step agent workflow for a billing question?
  phrasing_ops: 4
  slug: ticexplorer-com-guide-api
- baseURL: https://api.ticexplorer.com
  baseurl_source: declared
  description: Which plan (and rate files) applies to a person.
  name: ticexplorer-com Plans API
  phrasing_intents:
  - id: find_plan
    intent: Find a health plan by name or EIN
    question: Which health plan covers a given employer or insurer?
  - id: get_plan
    intent: Get a plan and its rate files
    question: Where do I get the rate files for a plan?
  phrasing_ops: 2
  slug: ticexplorer-com-plans-api
- baseURL: https://api.ticexplorer.com
  baseurl_source: declared
  description: Places and clinicians → billing entities (TINs).
  name: ticexplorer-com Providers API
  phrasing_intents:
  - id: find_providers
    intent: Find locations and billing entities for a clinician
    question: Which billing entities cover a clinic or hospital near a ZIP code?
  phrasing_ops: 1
  slug: ticexplorer-com-providers-api
- baseURL: https://api.ticexplorer.com
  baseurl_source: declared
  description: Self-describing negotiated rate rows.
  name: ticexplorer-com Rates API
  phrasing_intents:
  - id: get_rates
    intent: Get negotiated rates for codes near a place
    question: How much would a patient pay for a CPT code at nearby providers under their plan?
  - id: get_rates_batch
    intent: Compare rates across several coverage routes
    question: Can I compare a patient's plan, Medicare and hospital cash prices for the same services in one call?
  phrasing_ops: 2
  slug: ticexplorer-com-rates-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/ticexplorer-com/capabilities/ticexplorer-com-capability-edges.yml
  title: ticexplorer-com Business Capability Map
  type: CapabilityMap
  url: capabilities/ticexplorer-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ticexplorer-com/agentic-access/ticexplorer-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ticexplorer-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ticexplorer-com/rules/ticexplorer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ticexplorer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ticexplorer-com/json-ld/ticexplorer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ticexplorer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ticexplorer-com/vocabulary/ticexplorer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ticexplorer-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ticexplorer-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ticexplorer-com/data-model/ticexplorer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ticexplorer-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ticexplorer-com/conventions/ticexplorer-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ticexplorer-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ticexplorer-com/authentication/ticexplorer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ticexplorer-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ticexplorer-com/scopes/ticexplorer-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ticexplorer-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/ticexplorer-com/errors/ticexplorer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ticexplorer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ticexplorer-com/conformance/ticexplorer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ticexplorer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ticexplorer-com/well-known/ticexplorer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ticexplorer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ticexplorer-com/hosts/ticexplorer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ticexplorer-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ticexplorer-com/security/ticexplorer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticexplorer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ticexplorer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.ticexplorer.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.ticexplorer.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.ticexplorer.com/v1/guide
- group: company
  title: ''
  type: Blog
  url: https://ticexplorer.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ticexplorer.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ticexplorer.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ticexplorer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ticexplorer.com/privacy
- group: commercial
  href: https://artifacts.apis.io/ticexplorer-com/terms/ticexplorer-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ticexplorer-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ticexplorer-com/privacy/ticexplorer-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ticexplorer-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ticexplorer-com/eligibility/ticexplorer-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ticexplorer-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ticexplorer-com/data-license/ticexplorer-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ticexplorer-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.ticexplorer.com/openapi.json
  - status: 401
    url: https://api.ticexplorer.com/mcp
  - status: 200
    url: https://ticexplorer.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: TiC Explorer provides a health plan price transparency API that offers negotiated health-care prices from every US health plan’s price transparency files, including plans, providers and billing codes, accessible over REST and MCP. $5 free to start.
image: https://ticexplorer.com/opengraph-image
json_schemas:
- name: AnalyticsRequest
  property_count: 10
  slug: ticexplorer-com-analytics-request
- name: ApiKeyCreated
  property_count: 4
  slug: ticexplorer-com-api-key-created
- name: ApiKeyList
  property_count: 2
  slug: ticexplorer-com-api-key-list
- name: ClaimRequest
  property_count: 8
  slug: ticexplorer-com-claim-request
- name: ClaimResult
  property_count: 7
  slug: ticexplorer-com-claim-result
- name: CodesResult
  property_count: 6
  slug: ticexplorer-com-codes-result
- name: KeyRequest
  property_count: 3
  slug: ticexplorer-com-key-request
- name: PlanDetail
  property_count: 2
  slug: ticexplorer-com-plan-detail
- name: PlanList
  property_count: 4
  slug: ticexplorer-com-plan-list
- name: ProvidersResult
  property_count: 8
  slug: ticexplorer-com-providers-result
- name: RatesRequest
  property_count: 8
  slug: ticexplorer-com-rates-request
- name: RatesResult
  property_count: 10
  slug: ticexplorer-com-rates-result
jsonld:
- class_count: 40
  name: Ticexplorer Com Context
  property_count: 145
  slug: ticexplorer-com-context
layout: provider
modified: '2026-10-31'
name: ticexplorer-com
nav: Providers
network: true
overview: 'ticexplorer-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Admin API, Analytics API, Claims API, and 5 more. Tagged areas include Health, Finance, Transparency, and Healthcare.


  The ticexplorer-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ticexplorer-com''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 21 more developer resources.'
plans:
- name: ticexplorer-com Plans Pricing
  plan_count: 0
  slug: ticexplorer-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: ticexplorer-com Rate Limits
  slug: ticexplorer-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: ticexplorer-com API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 1
  slug: ticexplorer-com-rules
scopes:
- name: ticexplorer-com Scopes
  scope_count: 1
  slug: ticexplorer-com-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.27
  coverage:
    artifact_dirs: 37
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 67.6
    developer_ergonomics: 48.1
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ticexplorer-com/ticexplorer-com-2026-11-03T144716.png
security:
- kind: authentication
  name: ticexplorer-com Authentication
  slug: ticexplorer-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ticexplorer-com Domain Security
  slug: ticexplorer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ticexplorer-com-codes-skill
  slug: ticexplorer-com-codes-skill
  url: https://artifacts.apis.io/ticexplorer-com/skills/ticexplorer-com-codes-skill.md
- name: ticexplorer-com-plans-skill
  slug: ticexplorer-com-plans-skill
  url: https://artifacts.apis.io/ticexplorer-com/skills/ticexplorer-com-plans-skill.md
- name: ticexplorer-com-providers-skill
  slug: ticexplorer-com-providers-skill
  url: https://artifacts.apis.io/ticexplorer-com/skills/ticexplorer-com-providers-skill.md
slug: ticexplorer-com
tags:
- Health
- Finance
- Transparency
- Healthcare
website: https://ticexplorer.com/
---
