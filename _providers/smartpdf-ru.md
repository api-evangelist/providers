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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: SmartPDF Agentic Access
  operation_count: 55
  slug: smartpdf-ru-agentic-access
  summary_line: 55 operations · 48 acting
api_count: 1
apis:
- baseURL: https://api.smartpdf.ru
  baseurl_source: declared
  description: The api-keys API from SmartPDF — 1 operation(s) for api-keys.
  name: SmartPDF API Keys API
  slug: smartpdf-ru-api-keys-api
- baseURL: https://api.smartpdf.ru
  baseurl_source: declared
  description: The operations API from SmartPDF — 47 operation(s) for operations.
  name: SmartPDF Operations API
  slug: smartpdf-ru-operations-api
- baseURL: https://api.smartpdf.ru
  baseurl_source: declared
  description: The pricing API from SmartPDF — 2 operation(s) for pricing.
  name: SmartPDF Pricing API
  slug: smartpdf-ru-pricing-api
- baseURL: https://api.smartpdf.ru
  baseurl_source: declared
  description: The tasks API from SmartPDF — 3 operation(s) for tasks.
  name: SmartPDF Tasks API
  slug: smartpdf-ru-tasks-api
- baseURL: https://api.smartpdf.ru
  baseurl_source: declared
  description: The upload API from SmartPDF — 2 operation(s) for upload.
  name: SmartPDF Upload API
  slug: smartpdf-ru-upload-api
artifact_total: 19
asyncapis:
- description: ''
  name: Smartpdf Ru Webhooks
  slug: smartpdf-ru-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/smartpdf-ru/agentic-access/smartpdf-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartpdf-ru-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/smartpdf-ru/plans/smartpdf-ru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartpdf-ru-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smartpdf-ru/rules/smartpdf-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/smartpdf-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/smartpdf-ru/json-ld/smartpdf-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartpdf-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/smartpdf-ru/vocabulary/smartpdf-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartpdf-ru-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smartpdf-ru/asyncapi/smartpdf-ru-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/smartpdf-ru-webhooks.yml
- group: design
  href: https://artifacts.apis.io/smartpdf-ru/data-model/smartpdf-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartpdf-ru-data-model.yml
- group: auth
  href: https://artifacts.apis.io/smartpdf-ru/authentication/smartpdf-ru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartpdf-ru-authentication.yml
- group: design
  href: https://artifacts.apis.io/smartpdf-ru/errors/smartpdf-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartpdf-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smartpdf-ru/conformance/smartpdf-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartpdf-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartpdf-ru/llms/smartpdf-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartpdf-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/smartpdf-ru/mcp/smartpdf-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smartpdf-ru-mcp.yml
- group: other
  href: https://artifacts.apis.io/smartpdf-ru/hosts/smartpdf-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartpdf-ru-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smartpdf.ru/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smartpdf.ru/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://smartpdf.ru/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://smartpdf.ru/developers
- group: start
  title: ''
  type: SignUp
  url: https://smartpdf.ru/register?from=dev
- group: start
  title: ''
  type: GettingStarted
  url: https://smartpdf.ru/developers/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.smartpdf.ru/
- group: docs
  title: ''
  type: APIReference
  url: https://smartpdf.ru/llms.txt
- group: auth
  href: https://artifacts.apis.io/smartpdf-ru/security/smartpdf-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartpdf-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartpdf.ru/
created: '2026-11-24'
description: SmartPDF is an online PDF conversion service based in Russia, offering free tools to convert, compress, merge, and edit PDF files. Users can transform documents between PDF, Word, Excel, PowerPoint, images, and other formats directly in the browser without installing software. The platform emphasizes privacy, speed, and server-side processing within Russia.
image: https://smartpdf.ru/og/home
json_schemas:
- name: CompressImagesRequest
  property_count: 4
  slug: smartpdf-ru-compress-images-request
- name: EditPdfRequest
  property_count: 3
  slug: smartpdf-ru-edit-pdf-request
- name: PhotoToPdfRequest
  property_count: 9
  slug: smartpdf-ru-photo-to-pdf-request
- name: RedactRequest
  property_count: 5
  slug: smartpdf-ru-redact-request
- name: ResizeImagesRequest
  property_count: 8
  slug: smartpdf-ru-resize-images-request
- name: WatermarkRequest
  property_count: 11
  slug: smartpdf-ru-watermark-request
jsonld:
- class_count: 64
  name: Smartpdf Ru Context
  property_count: 105
  slug: smartpdf-ru-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.smartpdf.ru.
  name: SmartPDF MCP Server
  slug: smartpdf-ru-mcp-yml
modified: '2026-11-24'
name: SmartPDF
nav: Providers
network: true
overview: 'SmartPDF publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including API Keys API, Operations API, Pricing API, and 2 more. Tagged areas include PDF, Conversion, Online Tool, Free, and Russia.


  The SmartPDF catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SmartPDF''s developer surface includes authentication, pricing, signup flow, getting-started guide, documentation, API reference, and 17 more developer resources.'
plans:
- name: SmartPDF Plans Pricing
  plan_count: 3
  slug: smartpdf-ru-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: SmartPDF API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 11
  slug: smartpdf-ru-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.05
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 68.2
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SmartPDF Authentication
  slug: smartpdf-ru-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SmartPDF Domain Security
  slug: smartpdf-ru-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: smartpdf-ru
tags:
- PDF
- Conversion
- Online Tool
- Free
- Russia
website: https://smartpdf.ru/
---
