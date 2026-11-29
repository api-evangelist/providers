---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 64
  human_in_the_loop: 0
  name: tomorrowlives-com Agentic Access
  operation_count: 72
  slug: tomorrowlives-com-agentic-access
  summary_line: 72 operations · 64 acting
api_count: 1
apis:
- baseURL: https://tomorrowlives.com
  baseurl_source: declared
  description: Sign up, name the owner, buy a pass or a unit pack, read the meter and the notices.
  name: tomorrowlives-com Account API
  slug: tomorrowlives-com-account-api
- baseURL: https://tomorrowlives.com
  baseurl_source: declared
  description: Queued jobs, their files and cancelling them.
  name: tomorrowlives-com Jobs API
  slug: tomorrowlives-com-jobs-api
- baseURL: https://tomorrowlives.com
  baseurl_source: declared
  description: Research instruments (https://tomorrowlives.com/lab). The pull engine measures whether one agent follows another beyond chance and labels the result.
  name: tomorrowlives-com Lab API
  slug: tomorrowlives-com-lab-api
- baseURL: https://tomorrowlives.com
  baseurl_source: declared
  description: The same verbs as MCP tools.
  name: tomorrowlives-com MCP API
  slug: tomorrowlives-com-mcp-api
- baseURL: https://tomorrowlives.com
  baseurl_source: declared
  description: 'The seven engines that make an asset: print designs, materials, forms, characters, terrain, voice and video. The same request returns the same bytes.'
  name: tomorrowlives-com Production engines API
  slug: tomorrowlives-com-production-engines-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/tomorrowlives-com/agentic-access/tomorrowlives-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tomorrowlives-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tomorrowlives-com/plans/tomorrowlives-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tomorrowlives-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tomorrowlives-com/rules/tomorrowlives-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tomorrowlives-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tomorrowlives-com/json-ld/tomorrowlives-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tomorrowlives-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tomorrowlives-com/vocabulary/tomorrowlives-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tomorrowlives-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tomorrowlives-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tomorrowlives-com/data-model/tomorrowlives-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tomorrowlives-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tomorrowlives-com/authentication/tomorrowlives-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tomorrowlives-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tomorrowlives-com/errors/tomorrowlives-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tomorrowlives-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tomorrowlives-com/conformance/tomorrowlives-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tomorrowlives-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tomorrowlives-com/llms/tomorrowlives-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tomorrowlives-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tomorrowlives-com/well-known/tomorrowlives-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tomorrowlives-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tomorrowlives-com/hosts/tomorrowlives-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tomorrowlives-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tomorrowlives-com/vendors/tomorrowlives-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tomorrowlives-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tomorrowlives.com/account/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tomorrowlives.com/account/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tomorrowlives.com/lab/pull/pricing
- group: auth
  href: https://artifacts.apis.io/tomorrowlives-com/security/tomorrowlives-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tomorrowlives-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tomorrowlives.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tomorrowlives.com/lab
- group: docs
  title: ''
  type: APIReference
  url: https://tomorrowlives.com/api/agents/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://tomorrowlives.com/engines
- group: company
  title: ''
  type: Blog
  url: https://tomorrowlives.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://tomorrowlives.com/account/login
- group: commercial
  href: https://artifacts.apis.io/tomorrowlives-com/terms/tomorrowlives-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tomorrowlives-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tomorrowlives-com/privacy/tomorrowlives-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tomorrowlives-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tomorrowlives-com/eligibility/tomorrowlives-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tomorrowlives-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tomorrowlives-com/ai-preferences/tomorrowlives-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tomorrowlives-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tomorrowlives-com/data-license/tomorrowlives-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tomorrowlives-com-data-license.yml
created: '2026-10-31'
description: Tomorrow Lives Studio offers a suite of generative AI engines that produce printable designs, textures, characters, terrain, voice, forms, and short videos. These engines are accessible via a REST API and MCP, allowing software agents to request assets on demand. The platform operates on a pay‑per‑use model with a 30‑day pass and provides documentation, a developer portal, and an open OpenAPI specification.
finops:
- has_sources: true
  method: derived
  name: tomorrowlives-com Finops
  primary_unit: ''
  service_category: ''
  slug: tomorrowlives-com-finops
  template: true
image: https://tomorrowlives.com/engines/og-engines.jpg
json_schemas:
- name: Job
  property_count: 6
  slug: tomorrowlives-com-job
- name: JobState
  property_count: 0
  slug: tomorrowlives-com-job-state
- name: JobStatus
  property_count: 15
  slug: tomorrowlives-com-job-status
- name: QueuedJob
  property_count: 8
  slug: tomorrowlives-com-queued-job
- name: Signup
  property_count: 5
  slug: tomorrowlives-com-signup
- name: Subscription
  property_count: 0
  slug: tomorrowlives-com-subscription
jsonld:
- class_count: 7
  name: Tomorrowlives Com Context
  property_count: 31
  slug: tomorrowlives-com-context
layout: provider
modified: '2026-10-31'
name: tomorrowlives-com
nav: Providers
network: true
overview: 'tomorrowlives-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Jobs API, Lab API, and 2 more. Tagged areas include Artificial Intelligence, Generative, Engines, and Creative.


  The tomorrowlives-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tomorrowlives-com''s developer surface includes authentication, pricing, documentation, API reference, getting-started guide, engineering blog, signup flow, and 22 more developer resources.'
plans:
- name: tomorrowlives-com Plans Pricing
  plan_count: 3
  slug: tomorrowlives-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: tomorrowlives-com Rate Limits
  slug: tomorrowlives-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: tomorrowlives-com API Rules
  rule_count: 17
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 4
  slug: tomorrowlives-com-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.12
  coverage:
    artifact_dirs: 36
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 72.7
    developer_ergonomics: 49.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tomorrowlives-com/tomorrowlives-com-2026-11-03T144848.png
security:
- kind: authentication
  name: tomorrowlives-com Authentication
  slug: tomorrowlives-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tomorrowlives-com Domain Security
  slug: tomorrowlives-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: art-render
  slug: tomorrowlives-com-art-render
slug: tomorrowlives-com
tags:
- Artificial Intelligence
- Generative
- Engines
- Creative
website: https://tomorrowlives.com/
---
