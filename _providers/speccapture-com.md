---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
  score: 24.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SpecCapture API provides endpoints for extracting data from engineering drawings. Documentation at the API reference page.
  name: SpecCapture API
  slug: speccapture-api
- baseURL: https://api.speccapture.com
  baseurl_source: declared
  description: 'SpecCapture API as documented publicly: 40 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SpecCapture API
  slug: speccapture-com-api
artifact_total: 9
asyncapis:
- description: ''
  name: Speccapture Com Webhooks
  slug: speccapture-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/speccapture-com/plans/speccapture-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/speccapture-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/speccapture-com/rules/speccapture-com-rules.yml
  title: ''
  type: Spectral
  url: rules/speccapture-com-rules.yml
- group: design
  href: https://artifacts.apis.io/speccapture-com/json-ld/speccapture-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/speccapture-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/speccapture-com/vocabulary/speccapture-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/speccapture-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/speccapture-com/asyncapi/speccapture-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/speccapture-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/speccapture-com/data-model/speccapture-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/speccapture-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/speccapture-com/conventions/speccapture-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/speccapture-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/speccapture-com/conventions/speccapture-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/speccapture-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/speccapture-com/authentication/speccapture-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/speccapture-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/speccapture-com/conformance/speccapture-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/speccapture-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/speccapture-com/llms/speccapture-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speccapture-com-llms.txt
- group: other
  href: https://artifacts.apis.io/speccapture-com/hosts/speccapture-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/speccapture-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://speccapture.com/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://speccapture.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://speccapture.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://speccapture.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://speccapture.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://speccapture.com/docs/quickstart/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.speccapture.com</code
- group: auth
  href: https://artifacts.apis.io/speccapture-com/security/speccapture-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speccapture-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://speccapture.com/
coverage:
  checked: '2026-11-25'
  detail: API documentation does not provide a machine‑readable OpenAPI, GraphQL, AsyncAPI or WSDL spec.
  evidence:
  - status: 404
    url: https://api.speccapture.com/openapi.json
  - status: 404
    url: https://api.speccapture.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SpecCapture provides a SaaS platform that extracts data from engineering drawings, reading title blocks, parts lists, revision history and other metadata. It offers a REST API with signed webhooks, supports PDF, TIFF, PNG, JPEG, BMP and WebP inputs, and can export results to Excel, CSV or JSON. Pricing starts at $79 per month with a free trial, and the service includes AI‑assisted assistants for developers.
image: https://speccapture.com/og.png
json_schemas:
- name: GetV1ViewLinksResponse
  property_count: 13
  slug: speccapture-com-get-v1-view-links-response
jsonld:
- class_count: 1
  name: Speccapture Com Context
  property_count: 13
  slug: speccapture-com-context
layout: provider
modified: '2026-11-25'
name: SpecCapture
nav: Providers
network: true
overview: 'SpecCapture is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering Drawings and Parts lists.


  The SpecCapture catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SpecCapture''s developer surface includes authentication, pricing, documentation, getting-started guide, and 17 more developer resources.'
plans:
- name: SpecCapture Plans Pricing
  plan_count: 5
  slug: speccapture-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: SpecCapture API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: speccapture-com-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 36.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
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
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SpecCapture Authentication
  slug: speccapture-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SpecCapture Domain Security
  slug: speccapture-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: speccapture-com
tags:
- Engineering Drawings
- Parts lists
website: https://speccapture.com/
---
