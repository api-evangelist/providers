---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Gajo Agentic Access
  operation_count: 33
  slug: gajo-io-agentic-access
  summary_line: 33 operations · 21 acting
api_count: 1
apis:
- baseURL: https://gajo.io/api/v1
  baseurl_source: declared
  description: Pro. Reusable, abstract split tests (variant names and percentages only, no URLs).
  name: Gajo A/B Templates API
  slug: gajo-io-a-b-templates-api
- baseURL: https://gajo.io/api/v1
  baseurl_source: declared
  description: Your plan, capabilities and usage. Available on every plan.
  name: Gajo Account API
  slug: gajo-io-account-api
- baseURL: https://gajo.io/api/v1
  baseurl_source: declared
  description: Click analytics per link. Free gets totals and 7-day history; Basic and Pro get full analytics.
  name: Gajo Analytics API
  slug: gajo-io-analytics-api
- baseURL: https://gajo.io/api/v1
  baseurl_source: declared
  description: 'Pro: one short link that sends iPhones and iPads to the App Store, Android devices to Google Play, and shows every other device a page with a QR code.'
  name: Gajo App Links API
  slug: gajo-io-app-links-api
- baseURL: https://gajo.io/api/v1
  baseurl_source: declared
  description: Pro. Attach a route or A/B template to a link and supply the concrete destination for each slot, including app deep links with store fallbacks.
  name: Gajo Bindings API
  slug: gajo-io-bindings-api
- baseURL: https://gajo.io/api/v1
  baseurl_source: declared
  description: Pro. Reusable, abstract device-routing templates (device slots only, no URLs).
  name: Gajo Route Templates API
  slug: gajo-io-route-templates-api
- baseURL: https://gajo.io/api/v1
  baseurl_source: declared
  description: Pro. One-off device or A/B rules stored on a single link. For reusable setups use route/A/B templates with bindings; a link's binding takes precedence over its per-URL rules.
  name: Gajo Routing Rules API
  slug: gajo-io-routing-rules-api
- baseURL: https://gajo.io/api/v1
  baseurl_source: declared
  description: Create, list, edit and deactivate short links. Batch shortening and editing destinations require Pro.
  name: Gajo URLs API
  slug: gajo-io-urls-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/gajo-io/capabilities/gajo-io-capability-edges.yml
  title: Gajo Business Capability Map
  type: CapabilityMap
  url: capabilities/gajo-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gajo-io/agentic-access/gajo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gajo-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gajo-io/plans/gajo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gajo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gajo-io/rules/gajo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gajo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gajo-io/json-ld/gajo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gajo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gajo-io/vocabulary/gajo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gajo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gajo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gajo-io/data-model/gajo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gajo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/gajo-io/errors/gajo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gajo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gajo-io/conformance/gajo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gajo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gajo-io/llms/gajo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gajo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/gajo-io/mcp/gajo-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gajo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gajo-io/mcp/gajo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gajo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gajo-io/well-known/gajo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gajo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gajo-io/hosts/gajo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gajo-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gajo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gajo.io/privacy
- group: auth
  href: https://artifacts.apis.io/gajo-io/authentication/gajo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gajo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gajo-io/security/gajo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gajo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gajo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gajo.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://gajo.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://gajo.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://gajo.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://gajo.io/account/signup
- group: operate
  title: ''
  type: Support
  url: https://gajo.io/account
created: '2026-11-09'
description: Gajo provides a free URL shortening service that creates compact, shareable links with QR codes and click analytics. No account is required for basic use, and free accounts receive API access without a credit card. The platform offers fast redirects, detailed analytics dashboards, and customizable short links, targeting developers and marketers who need quick, reliable link management.
image: https://img.gajo.io/s/og-preview.png
json_schemas:
- name: AbTemplateRequest
  property_count: 3
  slug: gajo-io-ab-template-request
- name: AppLinkRequest
  property_count: 5
  slug: gajo-io-app-link-request
- name: BindRequest
  property_count: 4
  slug: gajo-io-bind-request
- name: CreateRoutingRulesRequest
  property_count: 1
  slug: gajo-io-create-routing-rules-request
- name: MeResult
  property_count: 3
  slug: gajo-io-me-result
- name: MessageResult
  property_count: 3
  slug: gajo-io-message-result
- name: RouteTemplateRequest
  property_count: 3
  slug: gajo-io-route-template-request
- name: RoutingOverviewResult
  property_count: 3
  slug: gajo-io-routing-overview-result
- name: RoutingRuleResult
  property_count: 3
  slug: gajo-io-routing-rule-result
- name: RoutingRulesCreatedResult
  property_count: 3
  slug: gajo-io-routing-rules-created-result
- name: ShortenRequest
  property_count: 4
  slug: gajo-io-shorten-request
- name: UpdateRoutingRuleRequest
  property_count: 3
  slug: gajo-io-update-routing-rule-request
- name: UpdateUrlRequest
  property_count: 2
  slug: gajo-io-update-url-request
- name: UrlStatsResult
  property_count: 3
  slug: gajo-io-url-stats-result
- name: UsageResult
  property_count: 3
  slug: gajo-io-usage-result
jsonld:
- class_count: 35
  name: Gajo Io Context
  property_count: 70
  slug: gajo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at gajo.io.
  name: Gajo MCP Server
  slug: gajo-io-mcp-yml
modified: '2026-11-09'
name: Gajo
nav: Providers
network: true
overview: 'Gajo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including A/B Templates API, Account API, Analytics API, and 5 more. Tagged areas include URL Shorteners, Analytics, and Developer Tool.


  The Gajo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gajo''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: Gajo Plans Pricing
  plan_count: 3
  slug: gajo-io-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Gajo API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 4
  slug: gajo-io-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.93
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.9
    developer_ergonomics: 45.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gajo-io/gajo-io-2026-12-08T211255.png
security:
- kind: authentication
  name: Gajo Authentication
  slug: gajo-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gajo Domain Security
  slug: gajo-io-domain-security
  summary_line: DMARC
skill_count: 5
skills:
- name: gajo-io-app-link-management
  slug: gajo-io-app-link-management
  url: https://artifacts.apis.io/gajo-io/skills/gajo-io-app-link-management.md
- name: gajo-io-create-retrieve-list-route-templates
  slug: gajo-io-create-retrieve-list-route-templates
  url: https://artifacts.apis.io/gajo-io/skills/gajo-io-create-retrieve-list-route-templates.md
- name: gajo-io-manage-routing-rules
  slug: gajo-io-manage-routing-rules
  url: https://artifacts.apis.io/gajo-io/skills/gajo-io-manage-routing-rules.md
- name: gajo-io-manage-url-binding
  slug: gajo-io-manage-url-binding
  url: https://artifacts.apis.io/gajo-io/skills/gajo-io-manage-url-binding.md
- name: gajo-io-shorten-and-retrieve-url
  slug: gajo-io-shorten-and-retrieve-url
  url: https://artifacts.apis.io/gajo-io/skills/gajo-io-shorten-and-retrieve-url.md
slug: gajo-io
tags:
- URL Shorteners
- Analytics
- Developer Tool
website: https://gajo.io/
---
