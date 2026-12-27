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
    event_surface_described: verified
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
  score: 18.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'DocuHook API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: DocuHook API
  slug: docuhook-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Docuhook Com Webhooks
  slug: docuhook-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/docuhook-com/plans/docuhook-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docuhook-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/docuhook-com/rules/docuhook-com-rules.yml
  title: ''
  type: Spectral
  url: rules/docuhook-com-rules.yml
- group: design
  href: https://artifacts.apis.io/docuhook-com/json-ld/docuhook-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docuhook-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/docuhook-com/vocabulary/docuhook-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docuhook-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/docuhook-com/asyncapi/docuhook-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/docuhook-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/docuhook-com/data-model/docuhook-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docuhook-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/docuhook-com/conformance/docuhook-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docuhook-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/docuhook-com/hosts/docuhook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docuhook-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/docuhook-com/vendors/docuhook-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docuhook-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/docuhook-com/packages/docuhook-com-packages.yml
  title: ''
  type: SDKs
  url: packages/docuhook-com-packages.yml
- group: build
  href: https://artifacts.apis.io/docuhook-com/packages/docuhook-com-packages.yml
  title: ''
  type: Packages
  url: packages/docuhook-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rustemas
- group: auth
  href: https://artifacts.apis.io/docuhook-com/security/docuhook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docuhook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docuhook.com
- group: docs
  title: ''
  type: Documentation
  url: https://docuhook.com/docs
- group: company
  title: ''
  type: Blog
  url: https://docuhook.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docuhook.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://docuhook.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docuhook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docuhook.com/privacy
- group: other
  title: ''
  type: Cookies
  url: https://docuhook.com/cookies
coverage:
  checked: '2026-11-22'
  detail: Documentation at https://docuhook.com/docs provides HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL files were found.
  evidence:
  - status: 200
    url: https://docuhook.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: DocuHook provides a webhook-to-PDF service that merges JSON data with HTML templates to generate PDF documents. It supports synchronous rendering and asynchronous webhook bursts, offering integrations for WooCommerce, Stripe, Shopify, Zapier, n8n, and various web frameworks. The platform includes a sandbox for testing, multiple pricing plans, and detailed guides for developers to implement PDF generation in their applications without managing headless browsers.
image: https://docuhook.com/og-default.png
json_schemas:
- name: GetApiV1JobsIdResponse
  property_count: 1
  slug: docuhook-com-get-api-v1-jobs-id-response
- name: GetApiV1JobsIdResultResponse
  property_count: 2
  slug: docuhook-com-get-api-v1-jobs-id-result-response
- name: PostApiV1HooksRenderRequest
  property_count: 5
  slug: docuhook-com-post-api-v1-hooks-render-request
- name: PostApiV1HooksRenderResponse
  property_count: 3
  slug: docuhook-com-post-api-v1-hooks-render-response
- name: PostApiV1RenderRequest
  property_count: 5
  slug: docuhook-com-post-api-v1-render-request
- name: PostApiV1RenderResponse
  property_count: 3
  slug: docuhook-com-post-api-v1-render-response
jsonld:
- class_count: 6
  name: Docuhook Com Context
  property_count: 5
  slug: docuhook-com-context
layout: provider
modified: '2026-11-22'
name: DocuHook
nav: Providers
network: true
overview: 'DocuHook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Webhook, PDF, and Integration.


  The DocuHook catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DocuHook''s developer surface includes documentation, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: DocuHook Plans Pricing
  plan_count: 4
  slug: docuhook-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: DocuHook API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: docuhook-com-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 32.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DocuHook Domain Security
  slug: docuhook-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: docuhook-com
tags:
- Company
- Webhook
- PDF
- Integration
website: https://docuhook.com
---
