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
    error_semantics: derived
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only preview of federal innovation funding opportunities.
  name: RallyProp External API
  slug: rallyprop-external-api
- baseURL: https://eoqbgibebefvxxzadphf.supabase.co/functions/v1/external-api/v1
  baseurl_source: declared
  description: Custom read API. Postgres does the filtering and pagination. This document is generated from the schemas that validate those requests and responses.
  name: RallyProp API Openapi API
  slug: rallyprop-api-openapi-api
artifact_total: 12
asyncapis:
- description: ''
  name: Rallyprop Ai Webhooks
  slug: rallyprop-ai-webhooks
common:
- group: operate
  title: ''
  type: Support
  url: https://rallyprop.ai/help
- group: commercial
  href: https://artifacts.apis.io/rallyprop-ai/plans/rallyprop-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rallyprop-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rallyprop-ai/rules/rallyprop-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/rallyprop-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rallyprop-ai/json-ld/rallyprop-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rallyprop-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/rallyprop-ai/vocabulary/rallyprop-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rallyprop-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rallyprop-ai/asyncapi/rallyprop-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rallyprop-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rallyprop-ai/data-model/rallyprop-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rallyprop-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/rallyprop-ai/errors/rallyprop-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rallyprop-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rallyprop-ai/conformance/rallyprop-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rallyprop-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/rallyprop-ai/hosts/rallyprop-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rallyprop-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rallyprop-ai/vendors/rallyprop-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rallyprop-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://rallyprop.ai/security
- group: start
  title: ''
  type: Login
  url: https://app.rallyprop.ai/login
- group: auth
  href: https://artifacts.apis.io/rallyprop-ai/security/rallyprop-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rallyprop-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rallyprop.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rallyprop.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://rallyprop.ai/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://rallyprop.ai/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://rallyprop.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rallyprop.ai/privacy
created: '2026-11-22'
description: RallyProp.ai provides AI‑driven funding intelligence for small businesses, consultants, and R&D teams. It monitors SBIR, OTA, BAA, and other federal grant opportunities across DSIP, SAM.gov, DIU, and partner portals, delivering real‑time alerts, analytics, and integration via its MCP API. The platform offers a free trial, pricing tiers, and integrations with tools like monday.com, helping users efficiently discover and apply for non‑dilutive funding.
image: https://rallyprop.ai/api/og?title=Real-Time+SBIR+%26+Federal+R%26D+Alerts&subtitle=Stop+Refreshing+Portals.+Start+Winning.&type=product
json_schemas:
- name: Meta
  property_count: 2
  slug: rallyprop-ai-meta
- name: OpportunityDetail
  property_count: 2
  slug: rallyprop-ai-opportunity-detail
- name: OpportunityEventList
  property_count: 3
  slug: rallyprop-ai-opportunity-event-list
- name: OpportunityList
  property_count: 3
  slug: rallyprop-ai-opportunity-list
- name: SourceList
  property_count: 2
  slug: rallyprop-ai-source-list
jsonld:
- class_count: 12
  name: Rallyprop Ai Context
  property_count: 38
  slug: rallyprop-ai-context
layout: provider
modified: '2026-11-22'
name: RallyProp.ai
nav: Providers
network: true
overview: 'RallyProp.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including RallyProp API Openapi API, and 1 more. Tagged areas include Funding, Artificial Intelligence, Small Business, Consultants, and R&D.


  The RallyProp.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RallyProp.ai''s developer surface includes support, documentation, API reference, getting-started guide, pricing, and 15 more developer resources.'
plans:
- name: RallyProp.ai Plans Pricing
  plan_count: 3
  slug: rallyprop-ai-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: RallyProp.ai API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: rallyprop-ai-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 44.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: RallyProp.ai Domain Security
  slug: rallyprop-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rallyprop-ai
tags:
- Funding
- Artificial Intelligence
- Small Business
- Consultants
- R&D
website: https://rallyprop.ai/
---
