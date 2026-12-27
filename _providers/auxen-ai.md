---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    model_metadata: full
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Auxen Agentic Access
  operation_count: 71
  slug: auxen-ai-agentic-access
  summary_line: 71 operations · 45 acting
api_count: 1
apis:
- baseURL: https://api.auxen.ai
  baseurl_source: declared
  description: The Billing API from Auxen — 4 operation(s) for billing.
  name: Auxen Billing API
  slug: auxen-ai-billing-api
- baseURL: https://api.auxen.ai
  baseurl_source: declared
  description: The Deployments API from Auxen — 8 operation(s) for deployments.
  name: Auxen Deployments API
  slug: auxen-ai-deployments-api
- baseURL: https://api.auxen.ai
  baseurl_source: declared
  description: The Deprecated API from Auxen — 10 operation(s) for deprecated.
  name: Auxen Deprecated API
  slug: auxen-ai-deprecated-api
- baseURL: https://api.auxen.ai
  baseurl_source: declared
  description: The Inference API from Auxen — 2 operation(s) for inference.
  name: Auxen Inference API
  slug: auxen-ai-inference-api
- baseURL: https://api.auxen.ai
  baseurl_source: declared
  description: The Models API from Auxen — 2 operation(s) for models.
  name: Auxen Models API
  slug: auxen-ai-models-api
- baseURL: https://api.auxen.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Pay with USDC API from Auxen — 6 operation(s) for pay with usdc.
  name: Auxen Pay with USDC API
  slug: auxen-ai-pay-with-usdc-api
- baseURL: https://api.auxen.ai
  baseurl_source: declared
  description: The Scheduling API from Auxen — 3 operation(s) for scheduling.
  name: Auxen Scheduling API
  slug: auxen-ai-scheduling-api
- baseURL: https://api.auxen.ai
  baseurl_source: declared
  description: The Webhooks API from Auxen — 4 operation(s) for webhooks.
  name: Auxen Webhooks API
  slug: auxen-ai-webhooks-api
- baseURL: https://api.auxen.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Workers API from Auxen — 16 operation(s) for workers.
  name: Auxen Workers API
  slug: auxen-ai-workers-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/auxen-ai/capabilities/auxen-ai-capability-edges.yml
  title: Auxen Business Capability Map
  type: CapabilityMap
  url: capabilities/auxen-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/auxen-ai/agentic-access/auxen-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/auxen-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/auxen-ai/rate-limits/auxen-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/auxen-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/auxen-ai/plans/auxen-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auxen-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/auxen-ai/rules/auxen-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/auxen-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/auxen-ai/json-ld/auxen-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/auxen-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/auxen-ai/vocabulary/auxen-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/auxen-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/auxen-ai/data-model/auxen-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/auxen-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/auxen-ai/authentication/auxen-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/auxen-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/auxen-ai/lifecycle/auxen-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/auxen-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/auxen-ai/errors/auxen-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/auxen-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/auxen-ai/conformance/auxen-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auxen-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/auxen-ai/llms/auxen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auxen-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/auxen-ai/a2a/auxen-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/auxen-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/auxen-ai/well-known/auxen-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auxen-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/auxen-ai/hosts/auxen-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auxen-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/auxen-ai/vendors/auxen-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auxen-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://auxen.ai/security
- group: start
  title: ''
  type: Login
  url: https://auxen.ai/login
- group: auth
  href: https://artifacts.apis.io/auxen-ai/security/auxen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auxen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auxen.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://auxen.ai/docs/agents
- group: docs
  title: ''
  type: APIReference
  url: https://api.auxen.ai/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://auxen.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://auxen.ai/builders#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auxen.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auxen.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/auxen-ai
- group: commercial
  href: https://artifacts.apis.io/auxen-ai/terms/auxen-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auxen-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auxen-ai/privacy/auxen-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auxen-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auxen-ai/eligibility/auxen-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auxen-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/auxen-ai/ai-preferences/auxen-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/auxen-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/auxen-ai/data-license/auxen-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/auxen-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://auxen.ai/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://auxen.ai/openapi.json
  - status: null
    url: https://api.auxen.ai/openapi.json
  - status: 401
    url: https://api.auxen.ai/mcp
  - status: 200
    url: https://auxen.ai/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: Auxen provides an AI‑powered platform that lets users hire autonomous AI workers to monitor websites, track price changes, watch status pages, and perform automated actions. Users define jobs with a brief, schedule, and budget; the workers run on schedule, read only allowed sites, and report results via email, Slack, or other integrations. The service is billed per minute of AI compute and offers a free test run.
finops:
- has_sources: true
  method: derived
  name: Auxen Finops
  primary_unit: ''
  service_category: ''
  slug: auxen-ai-finops
  template: true
image: https://auxen.ai/favicon.ico
json_schemas:
- name: Deployment
  property_count: 19
  slug: auxen-ai-deployment
- name: Meta
  property_count: 2
  slug: auxen-ai-meta
- name: Model
  property_count: 20
  slug: auxen-ai-model
jsonld:
- class_count: 9
  name: Auxen Ai Context
  property_count: 43
  slug: auxen-ai-context
layout: provider
modified: '2026-11-02'
name: Auxen
nav: Providers
network: true
overview: 'Auxen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Billing API, Deployments API, Deprecated API, and 6 more. Tagged areas include Artificial Intelligence, Automation, Platform, Workers, and Productivity.


  The Auxen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Auxen''s developer surface includes authentication, documentation, API reference, support, pricing, and 29 more developer resources.'
plans:
- name: Auxen Plans Pricing
  plan_count: 2
  slug: auxen-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Auxen Rate Limits
  slug: auxen-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Auxen API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 5
  slug: auxen-ai-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.96
  coverage:
    artifact_dirs: 48
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/auxen-ai/auxen-ai-2026-12-08T193432.png
security:
- kind: authentication
  name: Auxen Authentication
  slug: auxen-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Auxen Domain Security
  slug: auxen-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: auxen-ai
tags:
- Artificial Intelligence
- Automation
- Platform
- Workers
- Productivity
website: https://auxen.ai/
---
