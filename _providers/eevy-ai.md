---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Eevy AI conversion optimization platform
  name: Eevy AI API
  slug: eevy-ai-api-2
- baseURL: https://eevy-v3-532047863820.europe-west3.run.app/api/external/v1
  baseurl_source: declared
  description: 'Eevy AI API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Eevy AI API
  slug: eevy-ai-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/eevy-ai/plans/eevy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eevy-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eevy-ai/rules/eevy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/eevy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/eevy-ai/json-ld/eevy-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eevy-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/eevy-ai/vocabulary/eevy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eevy-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eevy-ai/data-model/eevy-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eevy-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/eevy-ai/conformance/eevy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eevy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eevy-ai/llms/eevy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eevy-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/eevy-ai/well-known/eevy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eevy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/eevy-ai/hosts/eevy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eevy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/eevy-ai/vendors/eevy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eevy-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eevy.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eevy.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://eevy.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://eevy.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://eevy.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://eevy.ai/guides/getting-started
- group: auth
  href: https://artifacts.apis.io/eevy-ai/security/eevy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eevy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eevy.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.eevy.ai/api/mcp
  - status: 401
    url: https://mcp.eevy.ai/api/mcp
  - status: 200
    url: https://eevy.ai/
  reason: partner-login
  state: gated
created: '2026-11-06'
description: Eevy AI provides a conversion optimization engine for Shopify stores, using genetic algorithms to test and promote content, offers, and layouts that increase revenue. It offers product content, user‑generated content, custom sections, discounts, bundles, diagnostics, and multi‑store support, with integrations like Claude and MCP. Free plans cover up to 25,000 monthly visitors, and partners can earn commissions. The platform aims to boost e‑commerce performance through data‑driven testing and proven incremental revenue gains.
image: https://eevy.ai/opengraph-image
json_schemas:
- name: PostApiExternalV1QueryRequest
  property_count: 2
  slug: eevy-ai-post-api-external-v1-query-request
jsonld:
- class_count: 1
  name: Eevy Ai Context
  property_count: 2
  slug: eevy-ai-context
layout: provider
modified: '2026-11-06'
name: Eevy AI
nav: Providers
network: true
overview: 'Eevy AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shopify, Conversion Optimization, Artificial Intelligence, and E-Commerce.


  The Eevy AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eevy AI''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: Eevy AI Plans Pricing
  plan_count: 5
  slug: eevy-ai-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Eevy AI API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: eevy-ai-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 29.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eevy AI Domain Security
  slug: eevy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eevy-ai
tags:
- Company
- Shopify
- Conversion Optimization
- Artificial Intelligence
- E-Commerce
website: https://eevy.ai/
---
