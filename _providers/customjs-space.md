---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://e.customjs.io
  baseurl_source: declared
  description: 'CustomJS API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: CustomJS API
  slug: customjs-space-api
- description: Remote Model Context Protocol server (HTTP transport) exposing CustomJS tools to AI agents, documented as HTML/Markdown to PDF, Screenshot URLs, Website Scraping and JavaScript Execution; requests car
  name: CustomJS MCP Server
  slug: customjs-mcp-server
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/customjs-space/integrations/customjs-space-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/customjs-space-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/customjs-space/rate-limits/customjs-space-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/customjs-space-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/customjs-space/plans/customjs-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/customjs-space-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/customjs-space/rules/customjs-space-rules.yml
  title: ''
  type: Spectral
  url: rules/customjs-space-rules.yml
- group: design
  href: https://artifacts.apis.io/customjs-space/json-ld/customjs-space-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/customjs-space-context.jsonld
- group: design
  href: https://artifacts.apis.io/customjs-space/vocabulary/customjs-space-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/customjs-space-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/customjs-space/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/customjs-space/data-model/customjs-space-data-model.yml
  title: ''
  type: DataModel
  url: data-model/customjs-space-data-model.yml
- group: design
  href: https://artifacts.apis.io/customjs-space/conventions/customjs-space-conventions.yml
  title: ''
  type: Conventions
  url: conventions/customjs-space-conventions.yml
- group: auth
  href: https://artifacts.apis.io/customjs-space/authentication/customjs-space-authentication.yml
  title: ''
  type: Authentication
  url: authentication/customjs-space-authentication.yml
- group: design
  href: https://artifacts.apis.io/customjs-space/errors/customjs-space-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/customjs-space-problem-types.yml
- group: design
  href: https://artifacts.apis.io/customjs-space/conformance/customjs-space-conformance.yml
  title: ''
  type: Conformance
  url: conformance/customjs-space-conformance.yml
- group: other
  href: https://artifacts.apis.io/customjs-space/overlays/customjs-space-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customjs-space-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/customjs-space/llms/customjs-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/customjs-space-llms.txt
- group: build
  href: https://artifacts.apis.io/customjs-space/mcp/customjs-space-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/customjs-space-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/customjs-space/well-known/customjs-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/customjs-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/customjs-space/hosts/customjs-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/customjs-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/customjs-space/vendors/customjs-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/customjs-space-vendors.yml
- group: build
  href: https://artifacts.apis.io/customjs-space/packages/customjs-space-packages.yml
  title: ''
  type: SDKs
  url: packages/customjs-space-packages.yml
- group: build
  href: https://artifacts.apis.io/customjs-space/packages/customjs-space-packages.yml
  title: ''
  type: Packages
  url: packages/customjs-space-packages.yml
- group: auth
  href: https://artifacts.apis.io/customjs-space/security/customjs-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customjs-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.customjs.space/
- group: docs
  title: ''
  type: Documentation
  url: https://www.customjs.space/integration/native-api/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.customjs.space/integration/native-api/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.customjs.space/integration/make/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://www.customjs.space/help/
- group: company
  title: ''
  type: Blog
  url: https://www.customjs.space/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.customjs.space/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.customjs.space/
- group: start
  title: ''
  type: Login
  url: https://app.customjs.space/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.customjs.space/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.customjs.space/privacy-policy
- group: agent
  title: ''
  type: MCPServer
  url: https://www.customjs.space/integration/mcp
- group: commercial
  href: https://artifacts.apis.io/customjs-space/terms/customjs-space-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/customjs-space-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/customjs-space/privacy/customjs-space-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/customjs-space-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/customjs-space/eligibility/customjs-space-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/customjs-space-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/customjs-space/data-license/customjs-space-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/customjs-space-data-license.yml
created: '2026-11-04'
description: CustomJS (customjs.space), operated by TechnologyCircle GmbH, is an automation platform that lets you create and integrate custom JavaScript logic into Make.com, n8n, or as an HTTP API, and use it to integrate custom logic, generate PDFs from HTML, and capture website screenshots in any software. It offers a native HTTP API with documentation, Make and n8n integrations, and an MCP server reference describing tools for AI agents.
image: https://www.customjs.space/opengraph.png
json_schemas:
- name: PostAiScraperResponse
  property_count: 3
  slug: customjs-space-post-ai-scraper-response
- name: PostHtml2PdfRequest
  property_count: 1
  slug: customjs-space-post-html2-pdf-request
- name: PostJs1YourApiKeyRequest
  property_count: 3
  slug: customjs-space-post-js1-your-api-key-request
- name: PostPagesApiPageResponse
  property_count: 3
  slug: customjs-space-post-pages-api-page-response
- name: PostPagesFormSubmitA1B2C3D4XxxxXxxxXxxxXxxxxxxxxxxxRequest
  property_count: 4
  slug: customjs-space-post-pages-form-submit-a1-b2-c3-d4-xxxx-xxxx-xxxx-xxxxxxxxxxxx-request
- name: PostPdfTemplateInv8291ProdRequest
  property_count: 3
  slug: customjs-space-post-pdf-template-inv8291-prod-request
jsonld:
- class_count: 8
  name: Customjs Space Context
  property_count: 15
  slug: customjs-space-context
layout: provider
mcp_servers:
- description: ''
  name: CustomJS MCP Server
  slug: mcp
modified: '2026-11-04'
name: CustomJS
nav: Providers
network: true
overview: 'CustomJS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, JavaScript, Automation, PDF Generation, and Screenshots.


  The CustomJS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CustomJS''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: CustomJS Plans Pricing
  plan_count: 4
  slug: customjs-space-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 7
  name: CustomJS Rate Limits
  slug: customjs-space-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: CustomJS API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 1
  slug: customjs-space-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 47.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.56
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    conformance: derived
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
  name: CustomJS Authentication
  slug: customjs-space-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CustomJS Domain Security
  slug: customjs-space-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: generate-pdf-from-html
  slug: customjs-space-generate-pdf-from-html
  url: https://artifacts.apis.io/customjs-space/skills/customjs-space-generate-pdf-from-html.md
- name: run-javascript
  slug: customjs-space-run-javascript
  url: https://artifacts.apis.io/customjs-space/skills/customjs-space-run-javascript.md
- name: scrape-a-website
  slug: customjs-space-scrape-a-website
  url: https://artifacts.apis.io/customjs-space/skills/customjs-space-scrape-a-website.md
slug: customjs-space
tags:
- Company
- JavaScript
- Automation
- PDF Generation
- Screenshots
- No-Code
- Make
- n8n
- MCP
website: https://www.customjs.space/
---
