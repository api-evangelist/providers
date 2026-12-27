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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 71.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Redly Agentic Access
  operation_count: 136
  slug: redly-dev-agentic-access
  summary_line: 136 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.redly.dev/v1
  baseurl_source: declared
  description: The account API from Redly, for account.
  name: Redly Account API
  slug: redly-dev-account-api
- baseURL: https://api.redly.dev/v1
  baseurl_source: declared
  description: The Agent sign-up API from Redly, for agent sign-up.
  name: Redly Agent sign-up API
  slug: redly-dev-agent-sign-up-api
- baseURL: https://api.redly.dev/v1
  baseurl_source: declared
  description: The events API from Redly, for events.
  name: Redly Events API
  slug: redly-dev-events-api
- baseURL: https://api.redly.dev/v1
  baseurl_source: declared
  description: The monitors API from Redly, for monitors.
  name: Redly Monitors API
  slug: redly-dev-monitors-api
- baseURL: https://api.redly.dev/v1
  baseurl_source: declared
  description: The seo API from Redly, for seo.
  name: Redly Seo API
  slug: redly-dev-seo-api
- baseURL: https://api.redly.dev/v1
  baseurl_source: declared
  description: The social API from Redly, for social.
  name: Redly Social API
  slug: redly-dev-social-api
- baseURL: https://api.redly.dev/v1
  baseurl_source: declared
  description: The webhooks API from Redly, for webhooks.
  name: Redly Webhooks API
  slug: redly-dev-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Redly Dev Webhooks
  slug: redly-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/redly-dev/agentic-access/redly-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/redly-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/redly-dev/rate-limits/redly-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redly-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/redly-dev/plans/redly-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redly-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/redly-dev/rules/redly-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/redly-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/redly-dev/json-ld/redly-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/redly-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/redly-dev/vocabulary/redly-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redly-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/redly-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/redly-dev/asyncapi/redly-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/redly-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/redly-dev/data-model/redly-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redly-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/redly-dev/changelog/redly-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/redly-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/redly-dev/conventions/redly-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/redly-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/redly-dev/conventions/redly-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/redly-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/redly-dev/sandbox/redly-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/redly-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/redly-dev/security/redly-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/redly-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redly-dev/authentication/redly-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redly-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/redly-dev/lifecycle/redly-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/redly-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/redly-dev/lifecycle/redly-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/redly-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/redly-dev/errors/redly-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/redly-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/redly-dev/conformance/redly-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redly-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/redly-dev/overlays/redly-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/redly-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/redly-dev/llms/redly-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redly-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/redly-dev/mcp/redly-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/redly-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/redly-dev/mcp/redly-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/redly-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/redly-dev/well-known/redly-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/redly-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/redly-dev/well-known/redly-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/redly-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/redly-dev/well-known/redly-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redly-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/redly-dev/hosts/redly-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redly-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/redly-dev/integrations/redly-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/redly-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/redly-dev/vendors/redly-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redly-dev-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://redly.dev/platforms/tiktok/media
- group: company
  title: ''
  type: Website
  url: https://redly.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://redly.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://redly.dev/docs/social
- group: start
  title: ''
  type: DeveloperPortal
  url: https://redly.dev/solutions/developers
- group: company
  title: ''
  type: Blog
  url: https://redly.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://redly.dev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://redly.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://redly.dev/auth/signup
- group: start
  title: ''
  type: Login
  url: https://redly.dev/auth/login
- group: operate
  title: ''
  type: Support
  url: https://redly.dev/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redly.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redly.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redly.dev/privacy
- group: auth
  href: https://artifacts.apis.io/redly-dev/security/redly-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redly-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redly-dev/security/redly-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redly-dev-domain-security.yml
created: '2026-12-24'
description: 'Redly (Redly, LLC; redly.dev, harvested as ''Redly Docs'') sells a social media and market data API: one API key searches posts and comments across social platforms such as Xiaohongshu (RedNote), TikTok, Instagram, YouTube, X and Reddit, and returns website traffic and audience estimates, app download and revenue estimates, and Amazon rankings. Usage is credit-based and pay-per-result with a free credit allowance, and the company also offers an MCP server for AI agents.'
image: https://redly.dev/opengraph-image
json_schemas:
- name: DryRun
  property_count: 5
  slug: redly-dev-dry-run
jsonld:
- class_count: 2
  name: Redly Dev Context
  property_count: 6
  slug: redly-dev-context
layout: provider
mcp_servers:
- description: Official remote MCP server (Streamable HTTP) at https://redly.dev/mcp exposing the Redly API social, monitor and account operations as tools; each tool is made from the same operation as its REST endp
  name: Redly MCP server
  slug: redly-mcp-server
modified: '2026-12-24'
name: Redly
nav: Providers
network: true
overview: 'Redly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Agent sign-up API, Events API, and 4 more. Tagged areas include Company, Social Media, Social Data, Market Data, and Web Traffic.


  The Redly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Redly''s developer surface includes changelog, sandbox, authentication, documentation, API reference, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Redly Plans Pricing
  plan_count: 6
  slug: redly-dev-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Redly Rate Limits
  slug: redly-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Redly API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 9
  slug: redly-dev-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.46
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 74.1
    developer_ergonomics: 52.9
    discoverability: 86.7
    operational_transparency: 81.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Redly Authentication
  slug: redly-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Redly Domain Security
  slug: redly-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Redly Vulnerability Disclosure
  slug: redly-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: monitor-social-mentions
  slug: redly-dev-monitor-social-mentions
  url: https://artifacts.apis.io/redly-dev/skills/redly-dev-monitor-social-mentions.md
- name: research-social-topic
  slug: redly-dev-research-social-topic
  url: https://artifacts.apis.io/redly-dev/skills/redly-dev-research-social-topic.md
- name: website-traffic-report
  slug: redly-dev-website-traffic-report
  url: https://artifacts.apis.io/redly-dev/skills/redly-dev-website-traffic-report.md
slug: redly-dev
tags:
- Company
- Social Media
- Social Data
- Market Data
- Web Traffic
- App Analytics
- E-Commerce
- MCP
website: https://redly.dev/
---
