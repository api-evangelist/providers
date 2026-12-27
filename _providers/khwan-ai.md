---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 15.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Khwan REST API as documented in the API Reference. No machine‑readable contract was found.
  name: Khwan API
  slug: api
- baseURL: https://api.khwan.ai
  baseurl_source: declared
  description: 'Khwan API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Khwan API
  slug: khwan-ai-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/khwan-ai/plans/khwan-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/khwan-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/khwan-ai/rules/khwan-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/khwan-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/khwan-ai/json-ld/khwan-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/khwan-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/khwan-ai/vocabulary/khwan-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/khwan-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/khwan-ai/data-model/khwan-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/khwan-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/khwan-ai/conformance/khwan-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/khwan-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/khwan-ai/llms/khwan-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/khwan-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/khwan-ai/hosts/khwan-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/khwan-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/khwan-ai/vendors/khwan-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/khwan-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/khwanlabs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.khwan.ai</code
- group: auth
  href: https://artifacts.apis.io/khwan-ai/security/khwan-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khwan-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://khwan.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.khwan.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.khwan.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.khwan.ai/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://khwan.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://khwan.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://khwan.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: https://khwan.ai/contact
created: '2026-11-13'
description: Khwan provides a memory layer for AI agents, enabling persistent context, coherence gating, and continuous learning without handling the underlying model. It captures user corrections, distills them into standing rules, and supplies them to subsequent sessions, reducing token costs and improving agent performance. The platform is model‑agnostic, allowing any LLM to be used while Khwan manages memory and learning, offering a subscription‑based service for developers building AI‑driven applications.
image: https://khwan.ai/opengraph-image?5f4c77f4df1c69d4
json_schemas:
- name: GetLearningResponse
  property_count: 6
  slug: khwan-ai-get-learning-response
- name: PostCoresRequest
  property_count: 3
  slug: khwan-ai-post-cores-request
- name: PostPrepareRequest
  property_count: 3
  slug: khwan-ai-post-prepare-request
- name: PostPrepareResponse
  property_count: 6
  slug: khwan-ai-post-prepare-response
- name: PostVerifyRequest
  property_count: 2
  slug: khwan-ai-post-verify-request
- name: PostVerifyResponse
  property_count: 4
  slug: khwan-ai-post-verify-response
jsonld:
- class_count: 21
  name: Khwan Ai Context
  property_count: 39
  slug: khwan-ai-context
layout: provider
modified: '2026-11-13'
name: Khwan
nav: Providers
network: true
overview: 'Khwan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Agents, and Platform.


  The Khwan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Khwan''s developer surface includes documentation, API reference, getting-started guide, pricing, and 16 more developer resources.'
plans:
- name: Khwan Plans Pricing
  plan_count: 4
  slug: khwan-ai-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Khwan API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: khwan-ai-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 33.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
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
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/khwan-ai/khwan-ai-2026-12-08T222723.png
security:
- kind: domain-security
  name: Khwan Domain Security
  slug: khwan-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: khwan-ai
tags:
- Company
- Artificial Intelligence
- Memory
- Agents
- Platform
website: https://khwan.ai/
---
