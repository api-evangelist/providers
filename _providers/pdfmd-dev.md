---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 17.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PDF to Markdown conversion API providing PDF upload or URL conversion with rate limits and pricing.
  name: pdfmd.dev API
  slug: pdfmddev-api
- baseURL: https://pdfmd.dev
  baseurl_source: declared
  description: Send a PDF and get Markdown back as JSON. The converter keeps headings and reading order and writes tables as GitHub-flavoured Markdown. Each answer has the page count, the character offset of every p
  name: 'pdfmd.dev: PDF to Markdown API API'
  slug: pdfmd-dev-pdf-to-markdown-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/pdfmd-dev/rules/pdfmd-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pdfmd-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pdfmd-dev/json-ld/pdfmd-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pdfmd-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pdfmd-dev/vocabulary/pdfmd-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdfmd-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pdfmd-dev/data-model/pdfmd-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdfmd-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/pdfmd-dev/errors/pdfmd-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdfmd-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pdfmd-dev/conformance/pdfmd-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdfmd-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdfmd-dev/llms/pdfmd-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdfmd-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/pdfmd-dev/mcp/pdfmd-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pdfmd-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/pdfmd-dev/hosts/pdfmd-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdfmd-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfmd-dev/vendors/pdfmd-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdfmd-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdfmd.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://pdfmd.dev/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdfmd.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://pdfmd.dev/changelog
- group: auth
  href: https://artifacts.apis.io/pdfmd-dev/security/pdfmd-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfmd-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdfmd.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pdfmd.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pdfmd.dev/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://pdfmd.dev/sample
created: '2026-11-20'
description: PDFMD.dev provides a PDF to Markdown conversion service tailored for large language model (LLM) workflows. It offers a free personal API key for testing, with optional monthly plans for higher usage. Features include OCR extraction, clean Markdown output, and sample PDFs for quick evaluation. The platform is built by Dark Vector Cognition and targets developers integrating document processing into AI applications.
image: https://pdfmd.dev/opengraph-image?76cfd55460d5f8d4
json_schemas:
- name: ConvertResult
  property_count: 12
  slug: pdfmd-dev-convert-result
- name: ConvertUrlRequest
  property_count: 2
  slug: pdfmd-dev-convert-url-request
- name: OcrResult
  property_count: 16
  slug: pdfmd-dev-ocr-result
- name: OcrUrlRequest
  property_count: 3
  slug: pdfmd-dev-ocr-url-request
- name: Standing
  property_count: 18
  slug: pdfmd-dev-standing
jsonld:
- class_count: 9
  name: Pdfmd Dev Context
  property_count: 40
  slug: pdfmd-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at pdfmd.dev.
  name: pdfmd.dev MCP Server
  slug: pdfmd-dev-mcp-yml
modified: '2026-11-20'
name: pdfmd.dev
nav: Providers
network: true
overview: 'pdfmd.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including pdfmd.dev: PDF to Markdown API API, and 1 more. Tagged areas include PDF, Conversion, LLM, and OCR.


  The pdfmd.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  pdfmd.dev''s developer surface includes changelog, documentation, pricing, getting-started guide, and 15 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: pdfmd.dev API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 4
  slug: pdfmd-dev-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.7
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: pdfmd.dev Domain Security
  slug: pdfmd-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pdfmd-dev
tags:
- PDF
- Conversion
- LLM
- OCR
website: https://pdfmd.dev/
---
