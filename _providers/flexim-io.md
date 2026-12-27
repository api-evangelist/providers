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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Flexim API provides endpoints for managing collections, pages, filters, images, and SEO automation.
  name: Flexim API
  slug: flexim-api
- description: 'Flexim API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Flexim API
  slug: flexim-io-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/flexim-io/capabilities/flexim-io-capability-edges.yml
  title: Flexim Business Capability Map
  type: CapabilityMap
  url: capabilities/flexim-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/flexim-io/plans/flexim-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flexim-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flexim-io/rules/flexim-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flexim-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flexim-io/json-ld/flexim-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flexim-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flexim-io/vocabulary/flexim-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flexim-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flexim-io/data-model/flexim-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flexim-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/flexim-io/conventions/flexim-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flexim-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/flexim-io/conformance/flexim-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexim-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flexim-io/llms/flexim-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexim-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/flexim-io/well-known/flexim-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flexim-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/flexim-io/hosts/flexim-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flexim-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/flexim-io/vendors/flexim-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flexim-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flexim.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexim.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://flexim.io/pricing
- group: start
  title: ''
  type: Login
  url: https://flexim.io/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://flexim.io/docs/api-docs
- group: company
  title: ''
  type: Blog
  url: https://flexim.io/blog
- group: auth
  href: https://artifacts.apis.io/flexim-io/security/flexim-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexim-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flexim.io/
coverage:
  checked: '2026-11-08'
  detail: API documentation page is a JavaScript-rendered SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://flexim.io/docs/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Flexim provides a headless CMS focused on SEO automation, enabling content teams to generate optimized drafts, track performance, and integrate seamlessly with existing workflows. The platform offers AI‑assisted topic suggestions, draft generation, and analytics to improve search visibility without requiring deep SEO expertise.
image: https://flexim.io/og-image.png
json_schemas:
- name: PostApiV1MainDataCollectionsTestCollectionRequest
  property_count: 1
  slug: flexim-io-post-api-v1-main-data-collections-test-collection-request
- name: PutApiV1MainDataCollectionsBooks5F8D43E1A8C7F31D8C1B7B3ARequ
  property_count: 1
  slug: flexim-io-put-api-v1-main-data-collections-books5-f8-d43-e1-a8-c7-f31-d8-c1-b7-b3-arequ
jsonld:
- class_count: 2
  name: Flexim Io Context
  property_count: 1
  slug: flexim-io-context
layout: provider
modified: '2026-11-08'
name: Flexim
nav: Providers
network: true
overview: 'Flexim is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Headless CMS, Content Automation, Artificial Intelligence, and Marketing.


  The Flexim catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flexim''s developer surface includes pricing, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Flexim Plans Pricing
  plan_count: 3
  slug: flexim-io-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Flexim API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: flexim-io-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 29.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flexim-io/flexim-io-2026-12-08T205906.png
security:
- kind: domain-security
  name: Flexim Domain Security
  slug: flexim-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flexim-io
tags:
- SEO
- Headless CMS
- Content Automation
- Artificial Intelligence
- Marketing
website: https://flexim.io/
---
