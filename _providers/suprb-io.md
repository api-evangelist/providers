---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 1
  name: Suprb Agentic Access
  operation_count: 69
  slug: suprb-io-agentic-access
  summary_line: 69 operations · 52 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.suprb.io
  baseurl_source: declared
  description: The Account API from Suprb, for account.
  name: Suprb Account API
  slug: suprb-io-account-api
- baseURL: https://api.suprb.io
  baseurl_source: declared
  description: The Billing API from Suprb, for billing.
  name: Suprb Billing API
  slug: suprb-io-billing-api
- baseURL: https://api.suprb.io
  baseurl_source: declared
  description: The Browser API from Suprb, for browser.
  name: Suprb Browser API
  slug: suprb-io-browser-api
- baseURL: https://api.suprb.io
  baseurl_source: declared
  description: The Documents API from Suprb, for documents.
  name: Suprb Documents API
  slug: suprb-io-documents-api
- baseURL: https://api.suprb.io
  baseurl_source: declared
  description: The Jobs API from Suprb, for jobs.
  name: Suprb Jobs API
  slug: suprb-io-jobs-api
- baseURL: https://api.suprb.io
  baseurl_source: declared
  description: The Network API from Suprb, for network.
  name: Suprb Network API
  slug: suprb-io-network-api
- baseURL: https://api.suprb.io
  baseurl_source: declared
  description: The Products API from Suprb, for products.
  name: Suprb Products API
  slug: suprb-io-products-api
- baseURL: https://api.suprb.io
  baseurl_source: declared
  description: The Tools API from Suprb, for tools.
  name: Suprb Tools API
  slug: suprb-io-tools-api
- baseURL: https://api.suprb.io
  baseurl_source: declared
  description: The Web API from Suprb, for web.
  name: Suprb Web API
  slug: suprb-io-web-api
- baseURL: https://api.suprb.io
  baseurl_source: declared
  description: The Webhooks API from Suprb, for webhooks.
  name: Suprb Webhooks API
  slug: suprb-io-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Suprb Io Webhooks
  slug: suprb-io-webhooks
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suprb.io/privacy
- group: agent
  href: https://artifacts.apis.io/suprb-io/agentic-access/suprb-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suprb-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/suprb-io/rules/suprb-io-rules.yml
  title: ''
  type: Spectral
  url: rules/suprb-io-rules.yml
- group: design
  href: https://artifacts.apis.io/suprb-io/json-ld/suprb-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/suprb-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/suprb-io/vocabulary/suprb-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suprb-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/suprb-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/suprb-io/asyncapi/suprb-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/suprb-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/suprb-io/data-model/suprb-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suprb-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/suprb-io/conventions/suprb-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/suprb-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/suprb-io/conventions/suprb-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/suprb-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/suprb-io/sandbox/suprb-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/suprb-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/suprb-io/authentication/suprb-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/suprb-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/suprb-io/errors/suprb-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/suprb-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/suprb-io/conformance/suprb-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suprb-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suprb-io/llms/suprb-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suprb-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/suprb-io/mcp/suprb-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/suprb-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/suprb-io/well-known/suprb-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suprb-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/suprb-io/hosts/suprb-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/suprb-io-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.suprb.io
- group: start
  title: ''
  type: GettingStarted
  url: https://suprb.io/examples/brand-onboarding
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.suprb.io`
- group: auth
  href: https://artifacts.apis.io/suprb-io/security/suprb-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suprb-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suprb.io
- group: docs
  title: ''
  type: Documentation
  url: https://suprb.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://suprb.io/docs/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://suprb.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suprb.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://suprb.io/sign-up
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://suprb.io/openapi.json
  - status: 401
    url: https://api.suprb.io/mcp
  - status: 200
    url: https://suprb.io
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Suprb provides a pay‑per‑use web data API for developers and AI agents, offering capabilities such as web page scraping, crawling, structured data extraction, PDF text extraction, OCR, accessibility scanning, and rendering of JavaScript‑heavy pages. Users obtain a single API key and prepaid credit to call any of the 26 listed APIs, with transparent pricing, no subscription, and free credit for new accounts. The service respects robots.txt, does not bypass bot protections, and includes an MCP server for hosted agent integrations.
image: https://suprb.io/opengraph-image?6d1c3c5307e3de31
json_schemas:
- name: CheckInput
  property_count: 9
  slug: suprb-io-check-input
- name: CrawlInput
  property_count: 8
  slug: suprb-io-crawl-input
- name: PdfRenderInput
  property_count: 14
  slug: suprb-io-pdf-render-input
- name: RenderInput
  property_count: 8
  slug: suprb-io-render-input
- name: ScrapeInput
  property_count: 12
  slug: suprb-io-scrape-input
- name: ScreenshotInput
  property_count: 13
  slug: suprb-io-screenshot-input
jsonld:
- class_count: 36
  name: Suprb Io Context
  property_count: 107
  slug: suprb-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.suprb.io requiring OAuth.
  name: Suprb MCP Server
  slug: suprb-io-mcp-yml
modified: '2026-12-23'
name: Suprb
nav: Providers
network: true
overview: 'Suprb publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Billing API, Browser API, and 7 more. Tagged areas include Company, Web Scraping, Data Extraction, PDF Processing, and AI Integration.


  The Suprb catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Suprb''s developer surface includes sandbox, authentication, getting-started guide, documentation, API reference, pricing, signup flow, and 21 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Suprb API Rules
  rule_count: 50
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 8
  slug: suprb-io-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.16
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Suprb Authentication
  slug: suprb-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Suprb Domain Security
  slug: suprb-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: suprb-io-billing-topup
  slug: suprb-io-billing-topup
  url: https://artifacts.apis.io/suprb-io/skills/suprb-io-billing-topup.md
- name: suprb-io-manage-webhook-endpoint
  slug: suprb-io-manage-webhook-endpoint
  url: https://artifacts.apis.io/suprb-io/skills/suprb-io-manage-webhook-endpoint.md
- name: suprb-io-web-crawl-and-fetch
  slug: suprb-io-web-crawl-and-fetch
  url: https://artifacts.apis.io/suprb-io/skills/suprb-io-web-crawl-and-fetch.md
slug: suprb-io
tags:
- Company
- Web Scraping
- Data Extraction
- PDF Processing
- AI Integration
website: https://suprb.io
---
