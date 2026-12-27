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
    operation_distinctiveness: false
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
  score: 15.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Minimal AI platform providing AI-powered customer support integrations.
  name: Minimal AI API
  slug: minimal-ai-api-2
- description: Minimal AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Minimal AI API
  slug: minimal-ai-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/minimal-ai/plans/minimal-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minimal-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/minimal-ai/rules/minimal-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/minimal-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/minimal-ai/json-ld/minimal-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/minimal-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/minimal-ai/vocabulary/minimal-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/minimal-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/minimal-ai/data-model/minimal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/minimal-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/minimal-ai/conformance/minimal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minimal-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/minimal-ai/llms/minimal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minimal-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/minimal-ai/a2a/minimal-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/minimal-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/minimal-ai/well-known/minimal-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minimal-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/minimal-ai/hosts/minimal-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/minimal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/minimal-ai/vendors/minimal-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/minimal-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gominimal.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gominimal.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://gominimal.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://gominimal.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gominimal.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gominimal.ai/
- group: auth
  href: https://artifacts.apis.io/minimal-ai/security/minimal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minimal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gominimal.ai/
coverage:
  checked: '2026-12-22'
  detail: Documentation is provided as markdown without a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.gominimal.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Minimal AI provides advanced AI customer support agents for e‑commerce businesses. Their platform lets companies scale support operations without hiring additional staff, using AI agents that learn business processes and tone of voice within minutes. The solution integrates with popular e‑commerce tools and offers customizable workflows, analytics, and multi‑channel handling.
image: https://gominimal.ai/og-default.png
json_schemas:
- name: GetApiOrdersResponse
  property_count: 8
  slug: minimal-ai-get-api-orders-response
- name: PostApiProductsRequest
  property_count: 1
  slug: minimal-ai-post-api-products-request
- name: PostApiProductsResponse
  property_count: 6
  slug: minimal-ai-post-api-products-response
jsonld:
- class_count: 3
  name: Minimal Ai Context
  property_count: 15
  slug: minimal-ai-context
layout: provider
modified: '2026-12-21'
name: Minimal AI
nav: Providers
network: true
overview: 'Minimal AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Service, E-Commerce, Software-as-a-Service, and Automation.


  The Minimal AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Minimal AI''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Minimal AI Plans Pricing
  plan_count: 21
  slug: minimal-ai-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Minimal AI API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: minimal-ai-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 29.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.65
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Minimal AI Domain Security
  slug: minimal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: minimal-ai
tags:
- Artificial Intelligence
- Customer Service
- E-Commerce
- Software-as-a-Service
- Automation
website: https://gominimal.ai/
---
