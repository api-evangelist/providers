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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API and CLI for Pagefully
  name: Pagefully API
  slug: pagefully-api
- description: 'Pagefully API as documented publicly: 35 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Pagefully API
  slug: pagefully-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/pagefully-com/plans/pagefully-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagefully-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pagefully-com/rules/pagefully-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pagefully-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pagefully-com/json-ld/pagefully-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagefully-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagefully-com/vocabulary/pagefully-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagefully-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pagefully-com/data-model/pagefully-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagefully-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/pagefully-com/cli/pagefully-com-cli.yml
  title: ''
  type: CLI
  url: cli/pagefully-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/pagefully-com/changelog/pagefully-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pagefully-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pagefully-com/authentication/pagefully-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagefully-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pagefully-com/conformance/pagefully-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagefully-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagefully-com/llms/pagefully-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagefully-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pagefully-com/mcp/pagefully-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pagefully-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pagefully-com/well-known/pagefully-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagefully-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagefully-com/hosts/pagefully-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagefully-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagefully-com/vendors/pagefully-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagefully-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://pagefully.com/help
- group: auth
  title: ''
  type: Security
  url: https://pagefully.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://pagefully.com/app-store-screenshots/news
- group: start
  title: ''
  type: Login
  url: https://pagefully.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://pagefully.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://pagefully.com/help/getting-started/what-is-pagefully
- group: docs
  title: ''
  type: APIReference
  url: https://pagefully.com/developers
- group: auth
  href: https://artifacts.apis.io/pagefully-com/security/pagefully-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagefully-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagefully.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pagefully.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://pagefully.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagefully.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagefully.com/terms
coverage:
  checked: '2026-11-20'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://pagefully.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Pagefully creates custom App Store product pages for iOS apps, allowing developers to showcase screenshots and tailored content directly in the App Store. The service builds, updates, and submits these pages via App Store Connect, helping increase app visibility and installs. Pagefully is operated by VI Ventures LLC.
image: https://pagefully.com/opengraph-image?3eac5c9229ee59b1
json_schemas:
- name: GetV1AppsIdScreensResponse
  property_count: 4
  slug: pagefully-com-get-v1-apps-id-screens-response
- name: PatchApiV1AppsAppidPlanRequest
  property_count: 2
  slug: pagefully-com-patch-api-v1-apps-appid-plan-request
- name: PatchAppsAppidPlanRequest
  property_count: 2
  slug: pagefully-com-patch-apps-appid-plan-request
- name: PatchPagesPageidRequest
  property_count: 3
  slug: pagefully-com-patch-pages-pageid-request
- name: PostApiV1WebhooksRequest
  property_count: 2
  slug: pagefully-com-post-api-v1-webhooks-request
- name: PostAppsResponse
  property_count: 3
  slug: pagefully-com-post-apps-response
jsonld:
- class_count: 37
  name: Pagefully Com Context
  property_count: 35
  slug: pagefully-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at pagefully.com.
  name: Pagefully MCP Server
  slug: pagefully-com-mcp-yml
modified: '2026-11-20'
name: Pagefully
nav: Providers
network: true
overview: 'Pagefully is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile, App Store, Marketing, iOS, and Custom Pages.


  The Pagefully catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pagefully''s developer surface includes CLI, changelog, authentication, support, getting-started guide, API reference, documentation, and 20 more developer resources.'
plans:
- name: Pagefully Plans Pricing
  plan_count: 2
  slug: pagefully-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Pagefully API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: pagefully-com-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 39.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.6
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 68.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pagefully Authentication
  slug: pagefully-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pagefully Domain Security
  slug: pagefully-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pagefully-com
tags:
- Mobile
- App Store
- Marketing
- iOS
- Custom Pages
website: https://pagefully.com/
---
