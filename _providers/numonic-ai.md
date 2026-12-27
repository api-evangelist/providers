---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Numonic AI platform providing AI asset management and workflow tools. Documentation is at the Docs page.
  name: Numonic AI API
  slug: numonic-ai-api-2
- description: 'Numonic Ltd. API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Numonic Ltd. API
  slug: numonic-ai-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/numonic-ai/plans/numonic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/numonic-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/numonic-ai/rules/numonic-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/numonic-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/numonic-ai/json-ld/numonic-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/numonic-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/numonic-ai/vocabulary/numonic-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/numonic-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/numonic-ai/data-model/numonic-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/numonic-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/numonic-ai/conventions/numonic-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/numonic-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.numonic.ai/trust
- group: auth
  href: https://artifacts.apis.io/numonic-ai/authentication/numonic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/numonic-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/numonic-ai/conformance/numonic-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numonic-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/numonic-ai/llms/numonic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numonic-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/numonic-ai/well-known/numonic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/numonic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/numonic-ai/hosts/numonic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/numonic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/numonic-ai/vendors/numonic-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/numonic-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.numonic.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.numonic.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.numonic.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.numonic.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.numonic.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.numonic.ai/product/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.numonic.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.numonic.ai/docs/api/search-quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.numonic.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/numonic-ai/security/numonic-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/numonic-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/numonic-ai/security/numonic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numonic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://numonic.ai/
coverage:
  checked: '2026-11-20'
  detail: API endpoints require authentication and return 401 for OpenAPI and GraphQL discovery.
  evidence:
  - status: 0
    url: https://api.numonic.ai/openapi.json
  - status: 401
    url: https://app.numonic.ai/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-19'
description: Numonic Ltd. provides AI asset management tools for ComfyUI and Midjourney, offering workflow capture, organization, search, and collaboration. Their platform records every AI-generated prompt, setting, and iteration, ensuring transparency, reproducibility, and compliance for creators and enterprises. Based in London, UK, Numonic aims to bring memory to imagination, enabling creators to manage and govern AI-generated content at scale.
image: https://www.numonic.ai/api/og?title=Numonic%20AI&subtitle=AI-Native%20Digital%20Asset%20Management
json_schemas:
- name: PostApiV1AdminCrmDedupCandidatesCandidateRequest
  property_count: 3
  slug: numonic-ai-post-api-v1-admin-crm-dedup-candidates-candidate-request
- name: PostApiV1AdminCrmMergesRequest
  property_count: 5
  slug: numonic-ai-post-api-v1-admin-crm-merges-request
- name: PostApiV1AnnotationsRequest
  property_count: 4
  slug: numonic-ai-post-api-v1-annotations-request
- name: PostApiV1AssetsAssethNotesRequest
  property_count: 4
  slug: numonic-ai-post-api-v1-assets-asseth-notes-request
- name: PostApiV1PromptsRequest
  property_count: 7
  slug: numonic-ai-post-api-v1-prompts-request
- name: PostMcpRequest
  property_count: 4
  slug: numonic-ai-post-mcp-request
jsonld:
- class_count: 12
  name: Numonic Ai Context
  property_count: 29
  slug: numonic-ai-context
layout: provider
modified: '2026-11-19'
name: Numonic Ltd.
nav: Providers
network: true
overview: 'Numonic Ltd. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Asset Management, AI Generation, Creative Studios, Compliance, and Workflow Capture.


  The Numonic Ltd. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Numonic Ltd.''s developer surface includes authentication, pricing, documentation, changelog, engineering blog, getting-started guide, API reference, and 18 more developer resources.'
plans:
- name: Numonic Ltd. Plans Pricing
  plan_count: 4
  slug: numonic-ai-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Numonic Ltd. API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: numonic-ai-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 41.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.8
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 42.8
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
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Numonic Ltd. Authentication
  slug: numonic-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Numonic Ltd. Domain Security
  slug: numonic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Numonic Ltd. Trust Center
  slug: numonic-ai-trust-center
  summary_line: GDPR
slug: numonic-ai
tags:
- Asset Management
- AI Generation
- Creative Studios
- Compliance
- Workflow Capture
- Midjourney
- ComfyUI
website: https://numonic.ai/
---
