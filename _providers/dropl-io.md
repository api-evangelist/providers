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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: Dropl Agentic Access
  operation_count: 65
  slug: dropl-io-agentic-access
  summary_line: 65 operations · 40 acting
api_count: 2
apis:
- description: 'Official local (stdio) MCP server, @dropl/mcp, that lets AI coding agents create client sites and showcases, upload folders of media, fetch embed code, manage collections, and resolve client feedback '
  name: Dropl MCP
  slug: dropl-mcp
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Collection items API from Dropl, for collection items.
  name: Dropl Collection items API
  slug: dropl-io-collection-items-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Collections API from Dropl, for collections.
  name: Dropl Collections API
  slug: dropl-io-collections-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Device sign-in API from Dropl, for device sign-in.
  name: Dropl Device sign-in API
  slug: dropl-io-device-sign-in-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Embeds API from Dropl, for embeds.
  name: Dropl Embeds API
  slug: dropl-io-embeds-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Feedback API from Dropl, for feedback.
  name: Dropl Feedback API
  slug: dropl-io-feedback-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Meta API from Dropl, for meta.
  name: Dropl Meta API
  slug: dropl-io-meta-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Projects API from Dropl, for projects.
  name: Dropl Projects API
  slug: dropl-io-projects-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Showcases API from Dropl, for showcases.
  name: Dropl Showcases API
  slug: dropl-io-showcases-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Sites API from Dropl, for sites.
  name: Dropl Sites API
  slug: dropl-io-sites-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Uploads API from Dropl, for uploads.
  name: Dropl Uploads API
  slug: dropl-io-uploads-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Usage API from Dropl, for usage.
  name: Dropl Usage API
  slug: dropl-io-usage-api
- baseURL: https://www.dropl.io/api
  baseurl_source: declared
  description: The Videos API from Dropl, for videos.
  name: Dropl Videos API
  slug: dropl-io-videos-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/dropl-io/agentic-access/dropl-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dropl-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dropl-io/rate-limits/dropl-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dropl-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dropl-io/plans/dropl-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dropl-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dropl-io/rules/dropl-io-rules.yml
  title: ''
  type: Spectral
  url: rules/dropl-io-rules.yml
- group: design
  href: https://artifacts.apis.io/dropl-io/json-ld/dropl-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dropl-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/dropl-io/vocabulary/dropl-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dropl-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dropl-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dropl-io/data-model/dropl-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dropl-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dropl-io/changelog/dropl-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dropl-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/dropl-io/conventions/dropl-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dropl-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/dropl-io/conventions/dropl-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dropl-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dropl-io/scopes/dropl-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dropl-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/dropl-io/lifecycle/dropl-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dropl-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dropl-io/errors/dropl-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dropl-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dropl-io/conformance/dropl-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dropl-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/dropl-io/overlays/dropl-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dropl-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dropl-io/llms/dropl-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dropl-io-llms.txt
- group: build
  href: https://artifacts.apis.io/dropl-io/mcp/dropl-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dropl-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dropl-io/mcp/dropl-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dropl-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/dropl-io/hosts/dropl-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dropl-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dropl-io/integrations/dropl-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dropl-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dropl-io/vendors/dropl-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dropl-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dropl-io/packages/dropl-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dropl-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dropl-io/packages/dropl-io-packages.yml
  title: ''
  type: Packages
  url: packages/dropl-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/dropl-io/authentication/dropl-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dropl-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dropl-io/security/dropl-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dropl-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dropl.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dropl.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dropl.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.dropl.io/docs/ai-and-api/public-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dropl.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.dropl.io/signup
- group: start
  title: ''
  type: Login
  url: https://www.dropl.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dropl.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dropl.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.dropl.io/changelog
- group: operate
  title: ''
  type: Support
  url: https://www.dropl.io/contact
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.dropl.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.dropl.io/privacy
created: '2026-12-24'
description: 'Dropl (operated by Interactive Strategies LLC) hosts photos and videos for the client websites that web designers and agencies build: embeddable photo and video showcases, ad-free video hosting with a branded player, client-editable collections such as menus, inventory and events, and a feedback widget that lets clients request changes on their live site. It offers a versioned server-to-server REST API described by an OpenAPI 3.1 document, scoped API keys with an OAuth device sign-in flow, and an official MCP server (@dropl/mcp) that lets AI coding assistants such as Cursor and Claude Code set up galleries, collections and feedback.'
image: https://www.dropl.io/opengraph-image
json_schemas:
- name: FeedbackRequestDetail
  property_count: 26
  slug: dropl-io-feedback-request-detail
- name: Me
  property_count: 5
  slug: dropl-io-me
- name: Project
  property_count: 14
  slug: dropl-io-project
- name: ShowcaseDetail
  property_count: 26
  slug: dropl-io-showcase-detail
- name: ShowcaseItem
  property_count: 17
  slug: dropl-io-showcase-item
- name: UsageSummary
  property_count: 15
  slug: dropl-io-usage-summary
jsonld:
- class_count: 83
  name: Dropl Io Context
  property_count: 213
  slug: dropl-io-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 38 tools listed.
  name: Dropl MCP
  slug: dropl-mcp
modified: '2026-12-25'
name: Dropl
nav: Providers
network: true
overview: 'Dropl publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Collection items API, Collections API, Device sign-in API, and 10 more. Tagged areas include Company, Video Hosting, Media, Galleries, and Content Management.


  The Dropl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dropl''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Dropl Plans Pricing
  plan_count: 2
  slug: dropl-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Dropl Rate Limits
  slug: dropl-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Dropl API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 11
  slug: dropl-io-rules
scopes:
- name: Dropl Scopes
  scope_count: 13
  slug: dropl-io-scopes
  summary_line: 13 scopes
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 15.1
      score: 35.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.71
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 80.6
    developer_ergonomics: 52.9
    discoverability: 71.7
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dropl Authentication
  slug: dropl-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dropl Domain Security
  slug: dropl-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: dropl-collections-setup
  slug: dropl-io-collections-setup
  url: https://artifacts.apis.io/dropl-io/skills/dropl-io-collections-setup.md
- name: dropl-resolve-feedback
  slug: dropl-io-resolve-feedback
  url: https://artifacts.apis.io/dropl-io/skills/dropl-io-resolve-feedback.md
- name: dropl-upload-showcase
  slug: dropl-io-upload-showcase
  url: https://artifacts.apis.io/dropl-io/skills/dropl-io-upload-showcase.md
slug: dropl-io
tags:
- Company
- Video Hosting
- Media
- Galleries
- Content Management
- Web Design
- Agencies
- MCP
- AI Agents
website: https://www.dropl.io/
---
