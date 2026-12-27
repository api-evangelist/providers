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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'GenReady AI API as documented publicly: 33 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: GenReady AI API
  slug: genready-ai-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/genready-ai/capabilities/genready-ai-capability-edges.yml
  title: GenReady AI Business Capability Map
  type: CapabilityMap
  url: capabilities/genready-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/genready-ai/plans/genready-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genready-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/genready-ai/rules/genready-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/genready-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/genready-ai/json-ld/genready-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genready-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/genready-ai/vocabulary/genready-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genready-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/genready-ai/data-model/genready-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genready-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/genready-ai/conformance/genready-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genready-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genready-ai/llms/genready-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genready-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/genready-ai/well-known/genready-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genready-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/genready-ai/hosts/genready-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genready-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genready.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://genready.ai/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genready.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://genready.ai/auth/login
- group: company
  title: ''
  type: Blog
  url: https://genready.ai/blog
- group: auth
  href: https://artifacts.apis.io/genready-ai/security/genready-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genready-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genready.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://genready.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://genready.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://genready.ai/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://genready.ai/pricing
coverage:
  checked: '2026-11-09'
  detail: The provider's documentation pages are human-readable HTML but do not publish any OpenAPI, AsyncAPI, GraphQL, or other machine-readable specification.
  evidence:
  - status: 200
    url: https://genready.ai/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GenReady AI provides an AI Readiness Analyzer that evaluates websites for visibility to AI search engines such as ChatGPT, Perplexity, and Google AI Overviews. The service offers actionable recommendations to improve citation likelihood, covering technical SEO, content quality, schema markup, and crawlability. It aims to help businesses ensure their digital presence is discoverable and trusted by emerging AI-driven information platforms.
image: https://genready.ai/og-default-v2.png
json_schemas:
- name: GetApiV1FindingsRobotsGptbotBlockedA1B2C3D4E5F6A7B8Response
  property_count: 7
  slug: genready-ai-get-api-v1-findings-robots-gptbot-blocked-a1-b2-c3-d4-e5-f6-a7-b8-response
- name: GetReportsIdResponse
  property_count: 9
  slug: genready-ai-get-reports-id-response
- name: PostApiV1AnalyzeResponse
  property_count: 7
  slug: genready-ai-post-api-v1-analyze-response
- name: PostApiV1DomainsIdSiteAnalysesRequest
  property_count: 3
  slug: genready-ai-post-api-v1-domains-id-site-analyses-request
- name: PostApiV1FindingsVerifyRequest
  property_count: 4
  slug: genready-ai-post-api-v1-findings-verify-request
- name: PostV1InvoicesRequest
  property_count: 2
  slug: genready-ai-post-v1-invoices-request
jsonld:
- class_count: 27
  name: Genready Ai Context
  property_count: 51
  slug: genready-ai-context
layout: provider
modified: '2026-11-09'
name: GenReady AI
nav: Providers
network: true
overview: 'GenReady AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Analytics, Business, and Websites.


  The GenReady AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GenReady AI''s developer surface includes support, engineering blog, documentation, API reference, getting-started guide, pricing, and 15 more developer resources.'
plans:
- name: GenReady AI Plans Pricing
  plan_count: 3
  slug: genready-ai-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: GenReady AI API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: genready-ai-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 36.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.98
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 25.2
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genready-ai/genready-ai-2026-12-08T211720.png
security:
- kind: domain-security
  name: GenReady AI Domain Security
  slug: genready-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: genready-ai
tags:
- Artificial Intelligence
- SEO
- Analytics
- Business
- Websites
website: https://genready.ai/
---
