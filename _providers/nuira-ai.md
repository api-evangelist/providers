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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only API for AI assistants and automations, documented at https://nuira.ai/en/guides/nuira-api
  name: Nuira API
  slug: nuira-api
- baseURL: https://api.nuira.ai
  baseurl_source: declared
  description: 'Nuira API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nuira API
  slug: nuira-ai-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/nuira-ai/plans/nuira-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuira-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nuira-ai/rules/nuira-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nuira-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nuira-ai/json-ld/nuira-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nuira-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/nuira-ai/vocabulary/nuira-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nuira-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nuira-ai/data-model/nuira-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nuira-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/nuira-ai/conformance/nuira-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuira-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nuira-ai/llms/nuira-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuira-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/nuira-ai/well-known/nuira-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nuira-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/nuira-ai/hosts/nuira-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuira-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuira-ai/vendors/nuira-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuira-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nuira-ai/security/nuira-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuira-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuira.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://nuira.ai/en/guides
- group: docs
  title: ''
  type: APIReference
  url: https://nuira.ai/en/guides/nuira-api
- group: commercial
  title: ''
  type: Pricing
  url: https://nuira.ai/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuira.ai/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuira.ai/en/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://nuira.ai/en
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.nuira.ai/mcp
  - status: 200
    url: https://nuira.ai/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: Nuira provides a decision layer for ecommerce, connecting store, ad, and back‑office platforms such as Shopify, Meta Ads, Google Ads, Klaviyo, PrestaShop, Odoo and Gorgias. It calculates real profit margins by combining revenue with product costs (COGS) and ranks growth decisions by monetary impact, offering recommend‑only insights without writing back to connected accounts. Pricing starts at $99/mo with a 7‑day free trial.
image: https://nuira.ai/og-default.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: nuira-ai-post-mcp-request
jsonld:
- class_count: 1
  name: Nuira Ai Context
  property_count: 4
  slug: nuira-ai-context
layout: provider
modified: '2026-11-19'
name: Nuira
nav: Providers
network: true
overview: 'Nuira is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Artificial Intelligence, Analytics, and Profit.


  The Nuira catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nuira''s developer surface includes documentation, API reference, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: Nuira Plans Pricing
  plan_count: 5
  slug: nuira-ai-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Nuira API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: nuira-ai-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.57
  coverage:
    artifact_dirs: 17
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 32.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nuira Domain Security
  slug: nuira-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuira-ai
tags:
- Company
- E-Commerce
- Artificial Intelligence
- Analytics
- Profit
website: https://nuira.ai/
---
