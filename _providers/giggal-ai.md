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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.giggal.ai
  baseurl_source: declared
  description: 'Giggal.ai API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Giggal.ai API
  slug: giggal-ai-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/giggal-ai/plans/giggal-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/giggal-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/giggal-ai/rules/giggal-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/giggal-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/giggal-ai/json-ld/giggal-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/giggal-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/giggal-ai/vocabulary/giggal-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/giggal-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/giggal-ai/data-model/giggal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/giggal-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/giggal-ai/conventions/giggal-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/giggal-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/giggal-ai/conventions/giggal-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/giggal-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/giggal-ai/authentication/giggal-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/giggal-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/giggal-ai/conformance/giggal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/giggal-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/giggal-ai/llms/giggal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giggal-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/giggal-ai/hosts/giggal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/giggal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/giggal-ai/vendors/giggal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/giggal-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/giggal-ai/security/giggal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giggal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://giggal.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://giggal.ai/public/docs
- group: company
  title: ''
  type: Blog
  url: https://giggal.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://giggal.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://giggal.ai/sign-up
- group: other
  title: ''
  type: Affiliates
  url: https://giggal.ai/affiliates
- group: operate
  title: ''
  type: ContactUs
  url: https://giggal.ai/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://giggal.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://giggal.ai/terms-of-service
- group: other
  title: ''
  type: RefundPolicy
  url: https://giggal.ai/refund-policy
coverage:
  checked: '2026-11-10'
  detail: GraphQL endpoint https://api.giggal.ai/v1/graphql returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://api.giggal.ai/v1/graphql
  reason: auth-required
  state: gated
created: '2026-11-10'
description: Giggal.ai provides an email verification service and bulk email verifier that delivers real valid or invalid results for each address, including catch‑all, risky and SEG‑protected emails. It offers high accuracy (98.5%), free credits, and scalable pricing for businesses to clean email lists, improve deliverability, and reduce bounce rates.
image: https://giggal.ai/og-card.png
json_schemas:
- name: GetV1CatchallTaskidResponse
  property_count: 2
  slug: giggal-ai-get-v1-catchall-taskid-response
- name: GetV1CatchallTaskidResultsResponse
  property_count: 2
  slug: giggal-ai-get-v1-catchall-taskid-results-response
- name: GetV1CreditsResponse
  property_count: 2
  slug: giggal-ai-get-v1-credits-response
- name: GetV1JobsResponse
  property_count: 2
  slug: giggal-ai-get-v1-jobs-response
- name: PostV1CatchallRequest
  property_count: 1
  slug: giggal-ai-post-v1-catchall-request
- name: PostV1CatchallResponse
  property_count: 3
  slug: giggal-ai-post-v1-catchall-response
jsonld:
- class_count: 9
  name: Giggal Ai Context
  property_count: 13
  slug: giggal-ai-context
layout: provider
modified: '2026-11-10'
name: Giggal.ai
nav: Providers
network: true
overview: 'Giggal.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Verification, Software-as-a-Service, B2B, Data Cleaning, and Technology.


  The Giggal.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Giggal.ai''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Giggal.ai Plans Pricing
  plan_count: 9
  slug: giggal-ai-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Giggal.ai API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: giggal-ai-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/giggal-ai/giggal-ai-2026-12-08T212339.png
security:
- kind: authentication
  name: Giggal.ai Authentication
  slug: giggal-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Giggal.ai Domain Security
  slug: giggal-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: giggal-ai
tags:
- Email Verification
- Software-as-a-Service
- B2B
- Data Cleaning
- Technology
website: https://giggal.ai/
---
