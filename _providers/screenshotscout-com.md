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
    oss_agent_tooling: true
    oss_license_coverage: full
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
  score: 28.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Capture screenshots via POST or GET to the /v1/capture endpoint.
  name: Screenshot Capture API
  slug: screenshot-capture-api
- baseURL: https://api.screenshotscout.com
  baseurl_source: declared
  description: 'screenshotscout-com API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-31); not the provider''s own document.'
  name: screenshotscout-com API
  slug: screenshotscout-com-api
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/screenshotscout-com/rate-limits/screenshotscout-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/screenshotscout-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/screenshotscout-com/plans/screenshotscout-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenshotscout-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/screenshotscout-com/rules/screenshotscout-com-rules.yml
  title: ''
  type: Spectral
  url: rules/screenshotscout-com-rules.yml
- group: design
  href: https://artifacts.apis.io/screenshotscout-com/json-ld/screenshotscout-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/screenshotscout-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/screenshotscout-com/vocabulary/screenshotscout-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/screenshotscout-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/screenshotscout-com/data-model/screenshotscout-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/screenshotscout-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/screenshotscout-com/conventions/screenshotscout-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/screenshotscout-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/screenshotscout-com/authentication/screenshotscout-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/screenshotscout-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/screenshotscout-com/errors/screenshotscout-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/screenshotscout-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/screenshotscout-com/conformance/screenshotscout-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screenshotscout-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/screenshotscout-com/mcp/screenshotscout-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/screenshotscout-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/screenshotscout-com/mcp/screenshotscout-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/screenshotscout-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/screenshotscout-com/hosts/screenshotscout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screenshotscout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/screenshotscout-com/vendors/screenshotscout-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screenshotscout-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/screenshotscout-com/packages/screenshotscout-com-packages.yml
  title: ''
  type: Packages
  url: packages/screenshotscout-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screenshotscout.com/terms-of-service
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@screenshotscout/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screenshotscout.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/screenshotscout-com/security/screenshotscout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenshotscout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screenshotscout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://screenshotscout.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://screenshotscout.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://screenshotscout.com/docs
- group: operate
  title: ''
  type: Support
  url: https://screenshotscout.com/contact
- group: company
  title: ''
  type: Blog
  url: https://screenshotscout.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/screenshotscout
- group: commercial
  title: ''
  type: Pricing
  url: https://screenshotscout.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://screenshotscout.com/auth/signup
- group: commercial
  href: https://artifacts.apis.io/screenshotscout-com/terms/screenshotscout-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/screenshotscout-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/screenshotscout-com/privacy/screenshotscout-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/screenshotscout-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/screenshotscout-com/eligibility/screenshotscout-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/screenshotscout-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/screenshotscout-com/data-license/screenshotscout-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/screenshotscout-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Docs provide API details but no OpenAPI/AsyncAPI/GraphQL spec is published.
  evidence:
  - status: 200
    url: https://screenshotscout.com/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Screenshot Scout provides a powerful API that enables developers to capture high‑resolution screenshots of web pages, generate PDFs, and extract visual data programmatically. The service offers customizable viewport sizes, device emulation, and advanced rendering options, making it suitable for testing, monitoring, and content archiving. With a simple RESTful interface, developers can integrate screenshot capabilities into applications, CI pipelines, and monitoring tools, supporting authentication via API keys and rate‑limited usage plans.
image: https://screenshotscout.com/images/logo.svg
json_schemas:
- name: GetV1CaptureResponse
  property_count: 4
  slug: screenshotscout-com-get-v1-capture-response
- name: PostV1CaptureRequest
  property_count: 3
  slug: screenshotscout-com-post-v1-capture-request
- name: PostV1CaptureResponse
  property_count: 1
  slug: screenshotscout-com-post-v1-capture-response
jsonld:
- class_count: 3
  name: Screenshotscout Com Context
  property_count: 7
  slug: screenshotscout-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.screenshotscout.com.
  name: screenshotscout-com MCP Server
  slug: screenshotscout-com-mcp-yml
modified: '2026-10-31'
name: screenshotscout-com
nav: Providers
network: true
overview: 'screenshotscout-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Screenshots, Browser Automation, Developer Tools, and Software-as-a-Service.


  The screenshotscout-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  screenshotscout-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: screenshotscout-com Plans Pricing
  plan_count: 4
  slug: screenshotscout-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 8
  name: screenshotscout-com Rate Limits
  slug: screenshotscout-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: screenshotscout-com API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: screenshotscout-com-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 43.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.06
  coverage:
    artifact_dirs: 33
    catalog_earned: 75.8
    catalog_earned_first_party: 24.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 53.5
    discoverability: 60.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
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
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/screenshotscout-com/screenshotscout-com-2026-11-03T142847.png
security:
- kind: authentication
  name: screenshotscout-com Authentication
  slug: screenshotscout-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: screenshotscout-com Domain Security
  slug: screenshotscout-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: screenshotscout-com
tags:
- Screenshots
- Browser Automation
- Developer Tools
- Software-as-a-Service
website: https://screenshotscout.com/
---
