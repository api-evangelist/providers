---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flair.ai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Flair.ai API
  slug: flair-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/flair/rules/flair-rules.yml
  title: ''
  type: Spectral
  url: rules/flair-rules.yml
- group: design
  href: https://artifacts.apis.io/flair/json-ld/flair-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flair-context.jsonld
- group: design
  href: https://artifacts.apis.io/flair/vocabulary/flair-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flair-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flair/data-model/flair-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flair-data-model.yml
- group: design
  href: https://artifacts.apis.io/flair/conformance/flair-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flair-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flair/llms/flair-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flair-llms.txt
- group: agent
  href: https://artifacts.apis.io/flair/well-known/flair-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flair-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/flair/plans/flair-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flair-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/flair/hosts/flair-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flair-hosts.yml
- group: other
  href: https://artifacts.apis.io/flair/vendors/flair-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flair-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flair.ai/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://flair.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://flair.ai/resources/blog
- group: auth
  href: https://artifacts.apis.io/flair/security/flair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flair-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flair.ai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://flair.ai
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Flair.ai provides an AI-powered platform for creating studio-quality product photos, videos, and marketing assets in seconds. Users can generate realistic e‑commerce images, edit product photos, and produce AI‑enhanced videos without a photoshoot. The service offers bulk content generation, on‑model photography, and AI‑driven marketing tools for brands and retailers, with free trials and tiered pricing plans.
image: https://flair.ai/cdn-cgi/imagedelivery/i1XPW6iC_chU01_6tBPo8Q/27e80a51-e8fc-4197-4a9a-9d422bf1a200/public
json_schemas:
- name: PostApiV1AgentsDeleteResponse
  property_count: 7
  slug: flair-post-api-v1-agents-delete-response
- name: PostApiV1AgentsGetResponse
  property_count: 7
  slug: flair-post-api-v1-agents-get-response
- name: PostApiV1AgentsInterruptResponse
  property_count: 7
  slug: flair-post-api-v1-agents-interrupt-response
- name: PostApiV1AgentsListResponse
  property_count: 2
  slug: flair-post-api-v1-agents-list-response
- name: PostApiV1AgentsResponse
  property_count: 1
  slug: flair-post-api-v1-agents-response
- name: PostApiV1AgentsTurnsResponse
  property_count: 2
  slug: flair-post-api-v1-agents-turns-response
jsonld:
- class_count: 38
  name: Flair Context
  property_count: 26
  slug: flair-context
layout: provider
modified: '2026-12-02'
name: Flair.ai
nav: Providers
network: true
overview: 'Flair.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI product photography, Brand asset management, Human model generation, Advertising creative, and E-Commerce.


  The Flair.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flair.ai''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Flair.ai Plans Pricing
  plan_count: 8
  slug: flair-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Flair.ai API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: flair-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 25.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.42
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 25.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flair.ai Domain Security
  slug: flair-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flair
tags:
- AI product photography
- Brand asset management
- Human model generation
- Advertising creative
- E-Commerce
website: https://flair.ai
---
