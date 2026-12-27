---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: legivel Agentic Access
  operation_count: 10
  slug: legivel-com-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.legivel.com
  baseurl_source: declared
  description: The Health API from legivel — 1 operation(s) for health.
  name: legivel Health API
  slug: legivel-com-health-api
- baseURL: https://api.legivel.com
  baseurl_source: declared
  description: The Openapi.json API from legivel — 1 operation(s) for openapi.json.
  name: legivel Openapi.json API
  slug: legivel-com-openapi-json-api
- baseURL: https://api.legivel.com
  baseurl_source: declared
  description: The Render API from legivel — 1 operation(s) for render.
  name: legivel Render API
  slug: legivel-com-render-api
- baseURL: https://api.legivel.com
  baseurl_source: declared
  description: The Templates API from legivel — 3 operation(s) for templates.
  name: legivel Templates API
  slug: legivel-com-templates-api
- baseURL: https://api.legivel.com
  baseurl_source: declared
  description: The Usage API from legivel — 1 operation(s) for usage.
  name: legivel Usage API
  slug: legivel-com-usage-api
artifact_total: 20
common:
- group: auth
  href: https://artifacts.apis.io/legivel-com/well-known/legivel-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/legivel-com-security.txt
- group: auth
  href: https://artifacts.apis.io/legivel-com/well-known/legivel-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/legivel-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/legivel-com/well-known/legivel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/legivel-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/legivel-com/agentic-access/legivel-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/legivel-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/legivel-com/plans/legivel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/legivel-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/legivel-com/rules/legivel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/legivel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/legivel-com/json-ld/legivel-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/legivel-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/legivel-com/vocabulary/legivel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/legivel-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/legivel-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/legivel-com/data-model/legivel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/legivel-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/legivel-com/conventions/legivel-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/legivel-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/legivel-com/conventions/legivel-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/legivel-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/legivel-com/authentication/legivel-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/legivel-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/legivel-com/errors/legivel-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/legivel-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/legivel-com/conformance/legivel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/legivel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/legivel-com/llms/legivel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/legivel-com-llms.txt
- group: build
  href: https://artifacts.apis.io/legivel-com/mcp/legivel-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/legivel-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/legivel-com/mcp/legivel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/legivel-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/legivel-com/hosts/legivel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/legivel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/legivel-com/vendors/legivel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/legivel-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://legivel.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://legivel.com/changelog
- group: auth
  href: https://artifacts.apis.io/legivel-com/security/legivel-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/legivel-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/legivel-com/security/legivel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legivel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://legivel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://legivel.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.legivel.com/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://legivel.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://legivel.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legivel.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legivel.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.legivel.com
- group: operate
  title: ''
  type: Support
  url: https://legivel.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://legivel.com/signup
- group: start
  title: ''
  type: Login
  url: https://legivel.com/login
created: '2026-11-15'
description: Legivel provides a professional Markdown to PDF conversion service via a simple API. Users can send Markdown content and receive a typeset PDF with embedded fonts, vector graphics, and support for math, diagrams, and tables. The platform offers a free tier with 100 documents per month and paid plans starting at $19 per month, targeting developers, businesses, and enterprises needing high‑quality PDF generation without managing infrastructure.
image: https://legivel.com/brand/og/brand.png
json_schemas:
- name: RenderJsonDelivery
  property_count: 9
  slug: legivel-com-render-json-delivery
- name: RenderRequest
  property_count: 17
  slug: legivel-com-render-request
- name: RenderUploadReceipt
  property_count: 9
  slug: legivel-com-render-upload-receipt
- name: TemplateRenderRequest
  property_count: 3
  slug: legivel-com-template-render-request
- name: TemplateUpdate
  property_count: 5
  slug: legivel-com-template-update
- name: UsageReport
  property_count: 8
  slug: legivel-com-usage-report
jsonld:
- class_count: 22
  name: Legivel Com Context
  property_count: 95
  slug: legivel-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.legivel.com.
  name: legivel MCP Server
  slug: legivel-com-mcp-yml
modified: '2026-11-15'
name: legivel
nav: Providers
network: true
overview: 'legivel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, Openapi.json API, Render API, and 2 more. Tagged areas include Markdown, PDF, Conversion, and Software-as-a-Service.


  The legivel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  legivel''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, pricing, support, and 28 more developer resources.'
plans:
- name: legivel Plans Pricing
  plan_count: 5
  slug: legivel-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: legivel API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 7
  slug: legivel-com-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 75.6
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/legivel-com/legivel-com-2026-12-08T224318.png
security:
- kind: authentication
  name: legivel Authentication
  slug: legivel-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: legivel Domain Security
  slug: legivel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: legivel Vulnerability Disclosure
  slug: legivel-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: legivel-com-render-template
  slug: legivel-com-render-template
  url: https://artifacts.apis.io/legivel-com/skills/legivel-com-render-template.md
slug: legivel-com
tags:
- Markdown
- PDF
- Conversion
- Software-as-a-Service
website: https://legivel.com/
---
