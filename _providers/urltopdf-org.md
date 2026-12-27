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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 21.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Convert webpages to PDF via a simple HTTP API as documented on the developer portal.
  name: URL to PDF API
  slug: url-to-pdf-api
- baseURL: https://urltopdf.org
  baseurl_source: declared
  description: URL to PDF API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: URL to PDF API
  slug: urltopdf-org-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/urltopdf-org/plans/urltopdf-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urltopdf-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/urltopdf-org/rules/urltopdf-org-rules.yml
  title: ''
  type: Spectral
  url: rules/urltopdf-org-rules.yml
- group: design
  href: https://artifacts.apis.io/urltopdf-org/json-ld/urltopdf-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/urltopdf-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/urltopdf-org/vocabulary/urltopdf-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/urltopdf-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/urltopdf-org/data-model/urltopdf-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/urltopdf-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/urltopdf-org/conformance/urltopdf-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urltopdf-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/urltopdf-org/llms/urltopdf-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urltopdf-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/urltopdf-org/mcp/urltopdf-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/urltopdf-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/urltopdf-org/hosts/urltopdf-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/urltopdf-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/urltopdf-org/vendors/urltopdf-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/urltopdf-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/urltopdf-org/security/urltopdf-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urltopdf-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://urltopdf.org/
- group: docs
  title: ''
  type: Documentation
  url: https://urltopdf.org/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://urltopdf.org/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urltopdf.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://urltopdf.org/terms
coverage:
  checked: '2026-11-27'
  detail: The developer portal documents the API but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://urltopdf.org/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: URL to PDF provides a free web-based service that converts any publicly accessible webpage into a PDF document. Users can paste a URL or HTML content and receive a clean, full‑page PDF without needing to sign up. The service offers three free conversions per day and a paid Pro plan (£24/yr) for unlimited use. It runs on a headless Chromium engine, preserving JavaScript, fonts, images and layout. The platform is operated by Vertuvel LLP, a UK‑registered limited liability partnership, and does not store submitted URLs or generated PDFs beyond the short conversion process.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/2mtr0AO7t3Qblf6T901vdSAAxKn1/social-images/social-1780410469232-UTP-1000px.webp
json_schemas:
- name: GetApiMcpResponse
  property_count: 2
  slug: urltopdf-org-get-api-mcp-response
- name: PostApiPublicV1ConvertRequest
  property_count: 4
  slug: urltopdf-org-post-api-public-v1-convert-request
- name: PostApiPublicV1ConvertResponse
  property_count: 3
  slug: urltopdf-org-post-api-public-v1-convert-response
jsonld:
- class_count: 3
  name: Urltopdf Org Context
  property_count: 7
  slug: urltopdf-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at urltopdf.org.
  name: URL to PDF MCP Server
  slug: urltopdf-org-mcp-yml
modified: '2026-11-27'
name: URL to PDF
nav: Providers
network: true
overview: 'URL to PDF is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Conversion, Web Tool, and United Kingdom.


  The URL to PDF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  URL to PDF''s developer surface includes documentation, pricing, and 14 more developer resources.'
plans:
- name: URL to PDF Plans Pricing
  plan_count: 3
  slug: urltopdf-org-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: URL to PDF API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: urltopdf-org-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 26.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
  name: URL to PDF Domain Security
  slug: urltopdf-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urltopdf-org
tags:
- PDF
- Conversion
- Web Tool
- United Kingdom
website: https://urltopdf.org/
---
