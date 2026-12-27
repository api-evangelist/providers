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
    idempotency: documented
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
  score: 36.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ShipPDF REST API for managing PDFs, templates, batches and webhooks.
  name: ShipPDF API
  slug: shippdf-api
- baseURL: https://api.shippdf.com
  baseurl_source: declared
  description: 'ShipPDF API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: ShipPDF API
  slug: shippdf-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Shippdf Com Webhooks
  slug: shippdf-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/shippdf-com/plans/shippdf-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shippdf-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shippdf-com/rules/shippdf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shippdf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shippdf-com/json-ld/shippdf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shippdf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shippdf-com/vocabulary/shippdf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shippdf-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shippdf-com/asyncapi/shippdf-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shippdf-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shippdf-com/data-model/shippdf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shippdf-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/shippdf-com/conventions/shippdf-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shippdf-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/shippdf-com/conventions/shippdf-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shippdf-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/shippdf-com/authentication/shippdf-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shippdf-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/shippdf-com/conformance/shippdf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shippdf-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shippdf-com/llms/shippdf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shippdf-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shippdf-com/well-known/shippdf-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shippdf-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shippdf-com/hosts/shippdf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shippdf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shippdf-com/vendors/shippdf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shippdf-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shippdf.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://shippdf.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shippdf.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://shippdf.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://shippdf.com/media/landing/packing-slip-reference.webp
- group: start
  title: ''
  type: Login
  url: https://app.shippdf.com/users/log-in
- group: docs
  title: ''
  type: Documentation
  url: https://shippdf.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://shippdf.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://shippdf.com/docs/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://shippdf.com/docs/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShipPDF
- group: auth
  href: https://artifacts.apis.io/shippdf-com/security/shippdf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippdf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shippdf.com/
created: '2026-11-24'
description: 'shippdf-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://shippdf.com/og-image.png
json_schemas:
- name: GetV1DocumentsDocA1B2C3Response
  property_count: 1
  slug: shippdf-com-get-v1-documents-doc-a1-b2-c3-response
- name: GetV1DocumentsResponse
  property_count: 4
  slug: shippdf-com-get-v1-documents-response
- name: GetV1DocumentsResponse2
  property_count: 5
  slug: shippdf-com-get-v1-documents-response2
- name: PostV1DocumentsResponse
  property_count: 3
  slug: shippdf-com-post-v1-documents-response
jsonld:
- class_count: 4
  name: Shippdf Com Context
  property_count: 6
  slug: shippdf-com-context
layout: provider
modified: '2026-11-24'
name: ShipPDF
nav: Providers
network: true
overview: 'ShipPDF is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Document Generation, PDF Automation, No‑code Integration, Templates, and Labels.


  The ShipPDF catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ShipPDF''s developer surface includes authentication, support, pricing, documentation, engineering blog, getting-started guide, API reference, and 20 more developer resources.'
plans:
- name: ShipPDF Plans Pricing
  plan_count: 4
  slug: shippdf-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: ShipPDF API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: shippdf-com-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 41.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.86
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 29.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ShipPDF Authentication
  slug: shippdf-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ShipPDF Domain Security
  slug: shippdf-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shippdf-com
tags:
- Document Generation
- PDF Automation
- No‑code Integration
- Templates
- Labels
- Reporting
website: https://shippdf.com/
---
