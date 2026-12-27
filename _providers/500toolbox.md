---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for 500Toolbox's developer utilities -- PDF and Office conversion (PDF to Word/Excel/PowerPoint, Word and PowerPoint to PDF, PDF metadata), image processing (background removal, upscaling, wa
  name: 500Toolbox API
  slug: 500toolbox-api
- description: Remote MCP server exposing the 500Toolbox tools to MCP clients over the same API key and credit balance as the REST API, with setup instructions published in the MCP setup guide.
  name: 500Toolbox MCP Server
  slug: 500toolbox-mcp-server
artifact_total: 16
asyncapis:
- description: ''
  name: 500Toolbox Webhooks
  slug: 500toolbox-webhooks
common:
- group: build
  href: https://artifacts.apis.io/500toolbox/mcp/500toolbox-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/500toolbox-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/500toolbox/rules/500toolbox-rules.yml
  title: ''
  type: Spectral
  url: rules/500toolbox-rules.yml
- group: design
  href: https://artifacts.apis.io/500toolbox/json-ld/500toolbox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/500toolbox-context.jsonld
- group: design
  href: https://artifacts.apis.io/500toolbox/vocabulary/500toolbox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/500toolbox-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/500toolbox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/500toolbox/asyncapi/500toolbox-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/500toolbox-webhooks.yml
- group: design
  href: https://artifacts.apis.io/500toolbox/data-model/500toolbox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/500toolbox-data-model.yml
- group: auth
  href: https://artifacts.apis.io/500toolbox/authentication/500toolbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/500toolbox-authentication.yml
- group: design
  href: https://artifacts.apis.io/500toolbox/conformance/500toolbox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/500toolbox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/500toolbox/mcp/500toolbox-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/500toolbox-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/500toolbox/plans/500toolbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/500toolbox-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/500toolbox/llms/500toolbox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/500toolbox-llms.txt
- group: agent
  href: https://artifacts.apis.io/500toolbox/well-known/500toolbox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/500toolbox-well-known.yml
- group: other
  href: https://artifacts.apis.io/500toolbox/hosts/500toolbox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/500toolbox-hosts.yml
- group: other
  href: https://artifacts.apis.io/500toolbox/vendors/500toolbox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/500toolbox-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.500toolbox.com/api/dashboard/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.500toolbox.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.500toolbox.com/tools/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.500toolbox.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.500toolbox.com/api/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.500toolbox.com/tools/developer
- group: company
  title: ''
  type: Blog
  url: https://www.500toolbox.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.500toolbox.com/api/guides/quickstart
- group: auth
  href: https://artifacts.apis.io/500toolbox/security/500toolbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/500toolbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.500toolbox.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.500toolbox.com/api
created: '2026-12-04'
description: 500Toolbox provides a suite of free online tools for images, PDFs, video, and text, offering capabilities such as compression, conversion, resizing, and editing. The platform serves both casual users and developers, featuring an API and MCP for integration into applications. Based in Lahore, Pakistan, it offers free credits each month with API-key authentication for access to a range of PDF, image, converter, calculator, and developer utilities.
image: https://www.500toolbox.com/og-image.png
json_schemas:
- name: PostApiV1ToolsPingRequest
  property_count: 4
  slug: 500toolbox-post-api-v1-tools-ping-request
- name: PostApiV1ToolsQrGenerateRequest
  property_count: 3
  slug: 500toolbox-post-api-v1-tools-qr-generate-request
- name: PostApiV1ToolsSmtpTestRequest
  property_count: 4
  slug: 500toolbox-post-api-v1-tools-smtp-test-request
- name: PostApiV1ToolsWebScrapeRequest
  property_count: 3
  slug: 500toolbox-post-api-v1-tools-web-scrape-request
- name: PostHooksToolboxRequest
  property_count: 11
  slug: 500toolbox-post-hooks-toolbox-request
- name: PostHooksToolboxResponse
  property_count: 1
  slug: 500toolbox-post-hooks-toolbox-response
jsonld:
- class_count: 19
  name: 500Toolbox Context
  property_count: 32
  slug: 500toolbox-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.500toolbox.com requiring an API key.
  name: 500Toolbox MCP Server
  slug: 500toolbox-mcp-yml
modified: '2026-12-06'
name: 500Toolbox
nav: Providers
network: true
overview: '500Toolbox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tools, Free, and Lahore.


  The 500Toolbox catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  500Toolbox''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: 500Toolbox Plans Pricing
  plan_count: 3
  slug: 500toolbox-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: 500Toolbox API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: 500toolbox-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 40.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.26
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 38.0
    developer_ergonomics: 45.9
    discoverability: 66.7
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - pakistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 42.3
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
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/500toolbox/500toolbox-2026-12-08T090648.png
security:
- kind: authentication
  name: 500Toolbox Authentication
  slug: 500toolbox-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: 500Toolbox Domain Security
  slug: 500toolbox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: argon2-hash
  slug: argon2-hash
  url: https://artifacts.apis.io/500toolbox/skills/argon2-hash.md
slug: 500toolbox
tags:
- Company
- Tools
- Free
- Lahore
website: https://www.500toolbox.com
---
