---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.filetopdf.dev
  baseurl_source: declared
  description: 'FileToPDF.dev API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FileToPDF.dev API
  slug: filetopdf-dev-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/filetopdf-dev/rate-limits/filetopdf-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filetopdf-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filetopdf-dev/plans/filetopdf-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filetopdf-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filetopdf-dev/rules/filetopdf-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/filetopdf-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/filetopdf-dev/json-ld/filetopdf-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filetopdf-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/filetopdf-dev/vocabulary/filetopdf-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filetopdf-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/filetopdf-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filetopdf-dev/data-model/filetopdf-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filetopdf-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/filetopdf-dev/conventions/filetopdf-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filetopdf-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/filetopdf-dev/sandbox/filetopdf-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/filetopdf-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/filetopdf-dev/authentication/filetopdf-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filetopdf-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/filetopdf-dev/errors/filetopdf-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filetopdf-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filetopdf-dev/conformance/filetopdf-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filetopdf-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/filetopdf-dev/overlays/filetopdf-dev-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/filetopdf-dev-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/filetopdf-dev/mcp/filetopdf-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/filetopdf-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/filetopdf-dev/mcp/filetopdf-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/filetopdf-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/filetopdf-dev/hosts/filetopdf-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filetopdf-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/filetopdf-dev/vendors/filetopdf-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filetopdf-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/filetopdf-dev/security/filetopdf-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filetopdf-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filetopdf.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://filetopdf.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://filetopdf.dev/signup
- group: start
  title: ''
  type: Login
  url: https://filetopdf.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filetopdf.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filetopdf.dev/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://filetopdf.dev/cookies
- group: docs
  title: ''
  type: APIReference
  url: https://filetopdf.dev/file
- group: operate
  title: ''
  type: Support
  url: mailto:contact@filetopdf.dev
created: '2026-11-07'
description: FileToPDF.dev is a developer-focused API service that converts any document into a PDF with a single HTTP POST request. The platform exposes three endpoints -- File to PDF, HTML to PDF (rendered by headless Chromium), and Markdown to PDF -- and supports 130+ source formats including Word, Excel, PowerPoint, images, HTML, Markdown, EPUB, SVG, Visio, Apple iWork, Publisher, OpenDocument, RTF and TXT. Most documents convert in under a second, files are processed in-memory with zero data retention, and all processing takes place in the EU for GDPR compliance.
image: https://filetopdf.dev/icon.svg
json_schemas:
- name: PostHtmlRequest
  property_count: 2
  slug: filetopdf-dev-post-html-request
- name: PostMarkdownRequest
  property_count: 2
  slug: filetopdf-dev-post-markdown-request
jsonld:
- class_count: 2
  name: Filetopdf Dev Context
  property_count: 3
  slug: filetopdf-dev-context
layout: provider
mcp_servers:
- description: Official hosted Model Context Protocol server for FileToPDF.dev. Exposes four tools (get_account, convert_file, convert_html, convert_markdown) backed by the FileToPDF.dev REST API. Probed live via MC
  name: FileToPDF MCP Server
  slug: filetopdf
modified: '2026-11-07'
name: FileToPDF.dev
nav: Providers
network: true
overview: 'FileToPDF.dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Document Conversion, HTML to PDF, Markdown to PDF, and File Conversion.


  The FileToPDF.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FileToPDF.dev''s developer surface includes sandbox, authentication, pricing, signup flow, API reference, support, and 21 more developer resources.'
plans:
- name: FileToPDF.dev Plans Pricing
  plan_count: 6
  slug: filetopdf-dev-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 8
  name: FileToPDF.dev Rate Limits
  slug: filetopdf-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: FileToPDF.dev API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: filetopdf-dev-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 39.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 32.0
    discoverability: 68.3
    operational_transparency: 28.6
  previous_composite: 40.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FileToPDF.dev Authentication
  slug: filetopdf-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FileToPDF.dev Domain Security
  slug: filetopdf-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: filetopdf-dev-convert-file-to-pdf
  slug: filetopdf-dev-convert-file-to-pdf
  url: https://artifacts.apis.io/filetopdf-dev/skills/filetopdf-dev-convert-file-to-pdf.md
- name: filetopdf-dev-convert-html-to-pdf
  slug: filetopdf-dev-convert-html-to-pdf
  url: https://artifacts.apis.io/filetopdf-dev/skills/filetopdf-dev-convert-html-to-pdf.md
- name: filetopdf-dev-convert-markdown-to-pdf
  slug: filetopdf-dev-convert-markdown-to-pdf
  url: https://artifacts.apis.io/filetopdf-dev/skills/filetopdf-dev-convert-markdown-to-pdf.md
slug: filetopdf-dev
tags:
- PDF
- Document Conversion
- HTML to PDF
- Markdown to PDF
- File Conversion
- Headless Chromium
- Developer API
- GDPR
website: https://filetopdf.dev/
---
