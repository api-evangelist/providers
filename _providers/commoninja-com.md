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
    cli: three_quarters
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.commoninja.com
  baseurl_source: declared
  description: Common Ninja Platform API (developers.commoninja.com) for managing widgets, widget types, projects, CRM contacts and form submissions, and analytics, called at https://api.commoninja.com/platform/api/
  name: Common Ninja Platform API
  slug: commoninja-com-api
- description: 'API for Common Ninja developer-platform apps, documented at docs.commoninja.com: user details and tokens, e-commerce (store, products, product images, categories, scripts, customers, orders, coupons),'
  name: Common Ninja Developer Apps (Integrations) API
  slug: commoninja-com-integrations-api
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/commoninja-com/rate-limits/commoninja-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commoninja-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commoninja-com/plans/commoninja-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commoninja-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commoninja-com/rules/commoninja-com-rules.yml
  title: ''
  type: Spectral
  url: rules/commoninja-com-rules.yml
- group: design
  href: https://artifacts.apis.io/commoninja-com/json-ld/commoninja-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commoninja-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/commoninja-com/vocabulary/commoninja-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commoninja-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/commoninja-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/commoninja-com/data-model/commoninja-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commoninja-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/commoninja-com/components/commoninja-com-components.yml
  title: ''
  type: Components
  url: components/commoninja-com-components.yml
- group: build
  href: https://artifacts.apis.io/commoninja-com/cli/commoninja-com-cli.yml
  title: ''
  type: CLI
  url: cli/commoninja-com-cli.yml
- group: design
  href: https://artifacts.apis.io/commoninja-com/conventions/commoninja-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commoninja-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/commoninja-com/authentication/commoninja-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commoninja-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/commoninja-com/lifecycle/commoninja-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commoninja-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commoninja-com/conformance/commoninja-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commoninja-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/commoninja-com/overlays/commoninja-com-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/commoninja-com-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/commoninja-com/llms/commoninja-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commoninja-com-llms.txt
- group: build
  href: https://artifacts.apis.io/commoninja-com/mcp/commoninja-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/commoninja-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/commoninja-com/mcp/commoninja-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commoninja-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/commoninja-com/well-known/commoninja-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commoninja-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/commoninja-com/hosts/commoninja-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commoninja-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/commoninja-com/integrations/commoninja-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commoninja-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/commoninja-com/vendors/commoninja-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commoninja-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/commoninja-com/packages/commoninja-com-packages.yml
  title: ''
  type: SDKs
  url: packages/commoninja-com-packages.yml
- group: build
  href: https://artifacts.apis.io/commoninja-com/packages/commoninja-com-packages.yml
  title: ''
  type: Packages
  url: packages/commoninja-com-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.commoninja.com/
- group: auth
  href: https://artifacts.apis.io/commoninja-com/security/commoninja-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commoninja-com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.commoninja.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.commoninja.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.commoninja.com/docs/category/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.commoninja.com/docs/getting-started
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.commoninja.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.commoninja.com/support
- group: operate
  title: ''
  type: Community
  url: https://community.commoninja.com/
- group: company
  title: ''
  type: Blog
  url: https://www.commoninja.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CommonNinja
- group: commercial
  title: ''
  type: Pricing
  url: https://www.commoninja.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.commoninja.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.commoninja.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://commonninja.statuspage.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.commoninja.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commoninja.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/common-ninja
- group: other
  title: ''
  type: X
  url: https://x.com/commonninja
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@commonninja
- group: commercial
  href: https://artifacts.apis.io/commoninja-com/terms/commoninja-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commoninja-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commoninja-com/privacy/commoninja-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commoninja-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commoninja-com/eligibility/commoninja-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commoninja-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commoninja-com/ai-preferences/commoninja-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commoninja-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/commoninja-com/data-license/commoninja-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commoninja-com-data-license.yml
created: '2026-11-04'
description: Common Ninja (commoninja.com) is a no-code widget platform offering 200+ embeddable website widgets — reviews, social feeds, forms, chatbots, popups, booking widgets and more — that work on any website builder or CMS. Its Developer Platform (developers.commoninja.com, docs.commoninja.com) lets developers build and monetize apps, run a white-label widget platform, receive webhooks, and call Common Ninja APIs for users, e-commerce and more.
image: https://uploads.commoninja.com/1730890846335_cn-og.webp
json_schemas:
- name: GetPlatformApiV1Projects894F5Aed29F546C59F26022Bfccc5292Cont
  property_count: 6
  slug: commoninja-com-get-platform-api-v1-projects894-f5-aed29-f546-c59-f26022-bfccc5292-cont
- name: GetPlatformApiV1Projects894F5Aed29F546C59F26022Bfccc5292Cont2
  property_count: 12
  slug: commoninja-com-get-platform-api-v1-projects894-f5-aed29-f546-c59-f26022-bfccc5292-cont2
- name: GetPlatformApiV1Projects894F5Aed29F546C59F26022Bfccc5292Subm
  property_count: 6
  slug: commoninja-com-get-platform-api-v1-projects894-f5-aed29-f546-c59-f26022-bfccc5292-subm
- name: GetPlatformApiV1WidgetTypesResponse
  property_count: 6
  slug: commoninja-com-get-platform-api-v1-widget-types-response
- name: GetPlatformApiV1WidgetsResponse
  property_count: 6
  slug: commoninja-com-get-platform-api-v1-widgets-response
- name: PostPlatformApiV1WidgetsResponse
  property_count: 13
  slug: commoninja-com-post-platform-api-v1-widgets-response
jsonld:
- class_count: 16
  name: Commoninja Com Context
  property_count: 42
  slug: commoninja-com-context
layout: provider
mcp_servers:
- description: Official Common Ninja MCP server letting MCP clients create, update and manage Common Ninja widgets, read project CRM contacts/submissions and widget analytics. Hosted at https://mcp.commoninja.com/mc
  name: Common Ninja MCP Server
  slug: common-ninja-mcp-server
modified: '2026-11-04'
name: Common Ninja
nav: Providers
network: true
overview: 'Common Ninja is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Platform API, and 1 more. Tagged areas include Company, Widgets, No-Code, Website Builder, and White Label.


  The Common Ninja catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Common Ninja''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 41 more developer resources.'
plans:
- name: Common Ninja Plans Pricing
  plan_count: 5
  slug: commoninja-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Common Ninja Rate Limits
  slug: commoninja-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Common Ninja API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: commoninja-com-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 54.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.74
  coverage:
    artifact_dirs: 34
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Common Ninja Authentication
  slug: commoninja-com-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Common Ninja Domain Security
  slug: commoninja-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: commoninja-com-create-and-embed-widget
  slug: commoninja-com-create-and-embed-widget
  url: https://artifacts.apis.io/commoninja-com/skills/commoninja-com-create-and-embed-widget.md
- name: commoninja-com-read-crm
  slug: commoninja-com-read-crm
  url: https://artifacts.apis.io/commoninja-com/skills/commoninja-com-read-crm.md
- name: commoninja-com-update-widget
  slug: commoninja-com-update-widget
  url: https://artifacts.apis.io/commoninja-com/skills/commoninja-com-update-widget.md
slug: commoninja-com
tags:
- Company
- Widgets
- No-Code
- Website Builder
- White Label
- Webhook
- E-Commerce
- Developer Platform
website: https://www.commoninja.com/
---
