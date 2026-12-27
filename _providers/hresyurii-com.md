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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: HRES Agentic Access
  operation_count: 19
  slug: hresyurii-com-agentic-access
  summary_line: 19 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.hresyurii.com
  baseurl_source: declared
  description: Asynchronous jobs and batches for background removal, white backgrounds, Amazon main images, AI scenes and AI edits on product photos, with long-poll waits, webhooks and idempotent job creation.
  name: HRES API v2
  slug: hres-api-v2
- description: A remove.bg-compatible background removal endpoint (/v1.0/removebg) accepting remove.bg parameters, using the same keys and balance as API v2.
  name: HRES API v1 (remove.bg-compatible)
  slug: hres-api-v1
artifact_total: 17
asyncapis:
- description: ''
  name: Hresyurii Com Webhooks
  slug: hresyurii-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/hresyurii-com/agentic-access/hresyurii-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hresyurii-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hresyurii-com/rate-limits/hresyurii-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hresyurii-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hresyurii-com/plans/hresyurii-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hresyurii-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hresyurii-com/rules/hresyurii-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hresyurii-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hresyurii-com/json-ld/hresyurii-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hresyurii-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hresyurii-com/vocabulary/hresyurii-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hresyurii-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hresyurii-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hresyurii-com/asyncapi/hresyurii-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hresyurii-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hresyurii-com/data-model/hresyurii-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hresyurii-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hresyurii-com/conventions/hresyurii-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hresyurii-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/hresyurii-com/conventions/hresyurii-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hresyurii-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/hresyurii-com/errors/hresyurii-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hresyurii-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hresyurii-com/conformance/hresyurii-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hresyurii-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hresyurii-com/llms/hresyurii-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hresyurii-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hresyurii-com/hosts/hresyurii-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hresyurii-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hresyurii-com/vendors/hresyurii-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hresyurii-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hresyurii.com/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hresyurii.com/en/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/hresyurii-com/authentication/hresyurii-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hresyurii-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hresyurii.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.hresyurii.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://hresyurii.com/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://api.hresyurii.com/keys
- group: auth
  href: https://artifacts.apis.io/hresyurii-com/security/hresyurii-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hresyurii-com-domain-security.yml
created: '2026-12-16'
description: 'HRES (a product of YURII HRES TRADING L.L.C. SP.) is an AI product photo and video studio for e-commerce sellers: background removal, pure white backgrounds, Amazon main images, AI catalogue scenes and AI edits. Its API v1 is compatible with remove.bg (/v1.0/removebg), and API v2 is an asynchronous job and batch API with webhooks, sharing one credit balance priced from $0.01 per image. Website plans start at $8 a month.'
image: https://hresyurii.com/favicon.ico
json_schemas:
- name: Account
  property_count: 4
  slug: hresyurii-com-account
- name: Batch
  property_count: 10
  slug: hresyurii-com-batch
- name: JobMultipartRequest
  property_count: 10
  slug: hresyurii-com-job-multipart-request
- name: JobRequest
  property_count: 0
  slug: hresyurii-com-job-request
- name: Job
  property_count: 17
  slug: hresyurii-com-job
- name: Upload
  property_count: 7
  slug: hresyurii-com-upload
jsonld:
- class_count: 43
  name: Hresyurii Com Context
  property_count: 101
  slug: hresyurii-com-context
layout: provider
modified: '2026-12-16'
name: HRES
nav: Providers
network: true
overview: 'HRES publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API v2, and 1 more. Tagged areas include Background Removal, Image Processing, E-Commerce, Product Photography, and Artificial Intelligence.


  The HRES catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HRES''s developer surface includes authentication, documentation, pricing, signup flow, and 20 more developer resources.'
plans:
- name: HRES Plans Pricing
  plan_count: 3
  slug: hresyurii-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: HRES Rate Limits
  slug: hresyurii-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: HRES API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: hresyurii-com-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.57
  coverage:
    artifact_dirs: 23
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.6
    developer_ergonomics: 22.7
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HRES Authentication
  slug: hresyurii-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: HRES Domain Security
  slug: hresyurii-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: hres-white-background-job
  slug: hresyurii-com-white-background-job
  url: https://artifacts.apis.io/hresyurii-com/skills/hresyurii-com-white-background-job.md
slug: hresyurii-com
tags:
- Background Removal
- Image Processing
- E-Commerce
- Product Photography
- Artificial Intelligence
- Image
website: https://hresyurii.com
---
