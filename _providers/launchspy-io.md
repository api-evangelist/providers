---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LaunchSpy Agentic Access
  operation_count: 10
  slug: launchspy-io-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, stateless) that serves the same LaunchSpy records to AI agents as read-only tools and five workflow prompts. Authenticates with OAuth 2.0 (authorization code with P
  name: LaunchSpy MCP Server
  slug: launchspy-mcp-server
- baseURL: https://launchspy.io/api/v1
  baseurl_source: declared
  description: Meta ad creative, run dates and EU reach.
  name: LaunchSpy Ads API
  slug: launchspy-io-ads-api
- baseURL: https://launchspy.io/api/v1
  baseurl_source: declared
  description: What is known about a URL or a domain.
  name: LaunchSpy Analysis API
  slug: launchspy-io-analysis-api
- baseURL: https://launchspy.io/api/v1
  baseurl_source: declared
  description: Coaches, course creators and infopreneurs.
  name: LaunchSpy Creators API
  slug: launchspy-io-creators-api
- baseURL: https://launchspy.io/api/v1
  baseurl_source: declared
  description: Funnels behind the ads, with the X-Ray teardown.
  name: LaunchSpy Funnels API
  slug: launchspy-io-funnels-api
- baseURL: https://launchspy.io/api/v1
  baseurl_source: declared
  description: Market size by niche and country.
  name: LaunchSpy Markets API
  slug: launchspy-io-markets-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/launchspy-io/agentic-access/launchspy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/launchspy-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/launchspy-io/rate-limits/launchspy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/launchspy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/launchspy-io/plans/launchspy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchspy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/launchspy-io/rules/launchspy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/launchspy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/launchspy-io/json-ld/launchspy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/launchspy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/launchspy-io/vocabulary/launchspy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/launchspy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/launchspy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/launchspy-io/data-model/launchspy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/launchspy-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/launchspy-io/conventions/launchspy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/launchspy-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/launchspy-io/scopes/launchspy-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/launchspy-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/launchspy-io/lifecycle/launchspy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/launchspy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/launchspy-io/errors/launchspy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/launchspy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/launchspy-io/conformance/launchspy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/launchspy-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/launchspy-io/overlays/launchspy-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/launchspy-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/launchspy-io/llms/launchspy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchspy-io-llms.txt
- group: build
  href: https://artifacts.apis.io/launchspy-io/mcp/launchspy-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/launchspy-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/launchspy-io/mcp/launchspy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/launchspy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/launchspy-io/well-known/launchspy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launchspy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/launchspy-io/hosts/launchspy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/launchspy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/launchspy-io/integrations/launchspy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/launchspy-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/launchspy-io/vendors/launchspy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/launchspy-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/launchspy-io/packages/launchspy-io-packages.yml
  title: ''
  type: SDKs
  url: packages/launchspy-io-packages.yml
- group: build
  href: https://artifacts.apis.io/launchspy-io/packages/launchspy-io-packages.yml
  title: ''
  type: Packages
  url: packages/launchspy-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/launchspy-io/authentication/launchspy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launchspy-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/launchspy-io/security/launchspy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchspy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchspy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://launchspy.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://launchspy.io/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://launchspy.io/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://launchspy.io/pricing
- group: start
  title: ''
  type: Login
  url: https://launchspy.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.launchspy.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launchspy.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launchspy.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://launchspy.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/launchspyio
- group: other
  title: ''
  type: X
  url: https://x.com/LaunchSpyio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://launchspy.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://launchspy.io/privacy
created: '2026-12-25'
description: 'LaunchSpy is a competitive-intelligence platform for the infopreneur economy: a database of coaches, course creators and info-product sellers, the Meta ads they run (copy, run dates and the EU reach Meta publishes under the DSA), the funnels behind those ads, and the page builders, tracking pixels, payment tools and prices on each funnel. It is sold as a web app, a Chrome extension, a remote MCP server for AI agents and a read-only REST API with a published OpenAPI 3.1 contract.'
image: https://launchspy.io/og/launchspy-en.jpg
json_schemas:
- name: Ad
  property_count: 18
  slug: launchspy-io-ad
- name: Analysis
  property_count: 7
  slug: launchspy-io-analysis
- name: Creator
  property_count: 18
  slug: launchspy-io-creator
- name: CreatorStrategy
  property_count: 16
  slug: launchspy-io-creator-strategy
- name: Funnel
  property_count: 16
  slug: launchspy-io-funnel
- name: RisingCreator
  property_count: 13
  slug: launchspy-io-rising-creator
jsonld:
- class_count: 8
  name: Launchspy Io Context
  property_count: 80
  slug: launchspy-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at launchspy.io requiring OAuth; 10 tools listed.
  name: LaunchSpy MCP Server
  slug: io-launchspy-launchspy
modified: '2026-12-25'
name: LaunchSpy
nav: Providers
network: true
overview: 'LaunchSpy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Ads API, Analysis API, Creators API, and 3 more. Tagged areas include Company, Advertising, Ad Intelligence, Competitive Intelligence, and Marketing.


  The LaunchSpy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LaunchSpy''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, signup flow, support, and 32 more developer resources.'
plans:
- name: LaunchSpy Plans Pricing
  plan_count: 3
  slug: launchspy-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: LaunchSpy Rate Limits
  slug: launchspy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: LaunchSpy API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 1
  slug: launchspy-io-rules
scopes:
- name: LaunchSpy Scopes
  scope_count: 1
  slug: launchspy-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    base: 56.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.84
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: LaunchSpy Authentication
  slug: launchspy-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LaunchSpy Domain Security
  slug: launchspy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 7
skills:
- name: launchspy-io-agents
  slug: launchspy-io-AGENTS
  url: https://artifacts.apis.io/launchspy-io/skills/launchspy-io-AGENTS.md
- name: ad-swipe-file
  slug: launchspy-io-ad-swipe-file
  url: https://artifacts.apis.io/launchspy-io/skills/launchspy-io-ad-swipe-file.md
- name: competitor-watch
  slug: launchspy-io-competitor-watch
  url: https://artifacts.apis.io/launchspy-io/skills/launchspy-io-competitor-watch.md
- name: creative-strategy-coach
  slug: launchspy-io-creative-strategy-coach
  url: https://artifacts.apis.io/launchspy-io/skills/launchspy-io-creative-strategy-coach.md
- name: funnel-teardown
  slug: launchspy-io-funnel-teardown
  url: https://artifacts.apis.io/launchspy-io/skills/launchspy-io-funnel-teardown.md
- name: launchspy
  slug: launchspy-io-launchspy
  url: https://artifacts.apis.io/launchspy-io/skills/launchspy-io-launchspy.md
- name: niche-validation
  slug: launchspy-io-niche-validation
  url: https://artifacts.apis.io/launchspy-io/skills/launchspy-io-niche-validation.md
slug: launchspy-io
tags:
- Company
- Advertising
- Ad Intelligence
- Competitive Intelligence
- Marketing
- Creator Economy
- Funnels
- MCP
website: https://launchspy.io/
---
