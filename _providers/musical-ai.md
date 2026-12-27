---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Musical AI API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: Musical AI API
  slug: musical-ai-api
artifact_total: 11
asyncapis:
- description: ''
  name: Musical Ai Webhooks
  slug: musical-ai-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/musical-ai/well-known/musical-ai-vercel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/musical-ai-vercel-security.txt
- group: commercial
  href: https://artifacts.apis.io/musical-ai/plans/musical-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/musical-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/musical-ai/rules/musical-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/musical-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/musical-ai/json-ld/musical-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/musical-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/musical-ai/vocabulary/musical-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/musical-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/musical-ai/asyncapi/musical-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/musical-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/musical-ai/data-model/musical-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/musical-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/musical-ai/authentication/musical-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/musical-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/musical-ai/conformance/musical-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/musical-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/musical-ai/well-known/musical-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/musical-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/musical-ai/hosts/musical-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/musical-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/musical-ai/vendors/musical-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/musical-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wearemusical.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.wearemusical.ai/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.wearemusical.ai/press/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://vercel.com/docs/getting-started-with-vercel.md?from=llms-txt
- group: docs
  title: ''
  type: Documentation
  url: https://dev.wearemusical.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://vercel.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/musical-ai/security/musical-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musical-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wearemusical.ai
- group: other
  href: https://artifacts.apis.io/musical-ai/privacy/musical-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/musical-ai-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: Provider site returns a JavaScript shell that cannot be rendered to extract docs.
  evidence:
  - status: 200
    url: https://musical.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Musical AI provides an attribution and rights infrastructure for generative music, enabling rights holders to grant consent and track licensing for AI-generated works. The platform offers a consent layer, attribution metadata, and compliance tools for both rights holders and AI companies, ensuring that generated music respects existing catalogs and industry norms. It operates downstream of generation, focusing on output attribution without exposing model internals.
image: https://www.wearemusical.ai/images/og.jpg
json_schemas:
- name: PostV1BillingBuyRequest
  property_count: 2
  slug: musical-ai-post-v1-billing-buy-request
- name: PostV1BillingBuyResponse
  property_count: 3
  slug: musical-ai-post-v1-billing-buy-response
- name: PostV1RegistrarDomainsPriceRequest
  property_count: 1
  slug: musical-ai-post-v1-registrar-domains-price-request
- name: PostV1RegistrarDomainsSearchRequest
  property_count: 1
  slug: musical-ai-post-v1-registrar-domains-search-request
jsonld:
- class_count: 4
  name: Musical Ai Context
  property_count: 6
  slug: musical-ai-context
layout: provider
modified: '2026-10-29'
name: Musical AI
nav: Providers
network: true
overview: 'Musical AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Artificial Intelligence, Attribution, and Rights Management.


  The Musical AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Musical AI''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, and 16 more developer resources.'
plans:
- name: Musical AI Plans Pricing
  plan_count: 1
  slug: musical-ai-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Musical AI API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: musical-ai-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 17.9
      score: 20.2
      weight: 0.15
    base: 33.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 28.4
    developer_ergonomics: 34.9
    discoverability: 69.6
    operational_transparency: 31.0
  previous_composite: 34.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/musical-ai/musical-ai-2026-11-03T135923.png
security:
- kind: authentication
  name: Musical AI Authentication
  slug: musical-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Musical AI Domain Security
  slug: musical-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: musical-ai
tags:
- Company
- Music
- Artificial Intelligence
- Attribution
- Rights Management
- Generative AI
website: https://www.wearemusical.ai
---
