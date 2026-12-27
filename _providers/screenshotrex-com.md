---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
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
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ScreenshotRex API provides endpoints for capturing website screenshots and scrolling videos as described in the reference documentation.
  name: ScreenshotRex API
  slug: screenshotrex-api
- baseURL: https://screenshotrex.com
  baseurl_source: declared
  description: ScreenshotRex API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: ScreenshotRex API
  slug: screenshotrex-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/screenshotrex-com/plans/screenshotrex-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenshotrex-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/screenshotrex-com/rules/screenshotrex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/screenshotrex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/screenshotrex-com/json-ld/screenshotrex-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/screenshotrex-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/screenshotrex-com/vocabulary/screenshotrex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/screenshotrex-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/screenshotrex-com/data-model/screenshotrex-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/screenshotrex-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/screenshotrex-com/authentication/screenshotrex-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/screenshotrex-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/screenshotrex-com/conformance/screenshotrex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screenshotrex-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/screenshotrex-com/llms/screenshotrex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenshotrex-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/screenshotrex-com/well-known/screenshotrex-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/screenshotrex-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/screenshotrex-com/hosts/screenshotrex-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/screenshotrex-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screenshotrex.com/product/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://screenshotrex.com/product/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screenshotrex.com/product/legal/privacy
- group: auth
  href: https://artifacts.apis.io/screenshotrex-com/security/screenshotrex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenshotrex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screenshotrex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://screenshotrex.com/product/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://screenshotrex.com/product/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://screenshotrex.com/product/pricing
- group: other
  title: ''
  type: Playground
  url: https://screenshotrex.com/product/playground
- group: start
  title: ''
  type: SignUp
  url: https://screenshotrex.com/register
- group: docs
  title: ''
  type: MCPGuide
  url: https://screenshotrex.com/product/mcp-guide
coverage:
  checked: '2026-12-25'
  detail: Documentation is publicly accessible but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or MCP schema.
  evidence:
  - status: 200
    url: https://screenshotrex.com/product/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: ScreenshotRex provides a hosted website screenshot and scrolling‑video API. Developers can capture full‑page, mobile, or element screenshots as PNG, JPEG or WebP, and record scrolling pages as MP4, WebM or GIF via a REST interface or remote MCP. The service includes file storage, optional private S3‑compatible storage, and a free trial of 100 requests. Plans and pricing are listed on the site, with a playground for interactive testing.
image: https://screenshotrex.com/product-assets/screenshotrex-social.png
json_schemas:
- name: DeleteApiFilesRequest
  property_count: 1
  slug: screenshotrex-com-delete-api-files-request
- name: DeleteApiFilesResponse
  property_count: 2
  slug: screenshotrex-com-delete-api-files-response
- name: GetApiFilesResponse
  property_count: 13
  slug: screenshotrex-com-get-api-files-response
- name: PostApiScreenshotRequest
  property_count: 65
  slug: screenshotrex-com-post-api-screenshot-request
- name: PostApiScreenshotResponse
  property_count: 5
  slug: screenshotrex-com-post-api-screenshot-response
- name: PostMcpRequest
  property_count: 4
  slug: screenshotrex-com-post-mcp-request
jsonld:
- class_count: 8
  name: Screenshotrex Com Context
  property_count: 86
  slug: screenshotrex-com-context
layout: provider
modified: '2026-12-25'
name: ScreenshotRex
nav: Providers
network: true
overview: 'ScreenshotRex is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Screenshots, Web, and Automation.


  The ScreenshotRex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScreenshotRex''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 16 more developer resources.'
plans:
- name: ScreenshotRex Plans Pricing
  plan_count: 4
  slug: screenshotrex-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ScreenshotRex API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 1
  slug: screenshotrex-com-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 38.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ScreenshotRex Authentication
  slug: screenshotrex-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ScreenshotRex Domain Security
  slug: screenshotrex-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: screenshotrex-com
tags:
- Company
- Screenshots
- Web
- Automation
website: https://screenshotrex.com/
---
