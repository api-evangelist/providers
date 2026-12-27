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
  - scopes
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
    error_semantics: documented
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Kuaishou Open Platform (快手开放平台) exposes a JSON HTTP API for third-party applications, mini programs and merchant tools built on Kuaishou. Access is granted through a standard OAuth 2.0 authorizati
  name: Kuaishou Open Platform API
  slug: open-platform
- description: Kwai for Business is Kuaishou's international advertising and marketing platform for the Kwai app. Its developer portal at developers.kwai.com documents a marketing API served from the /rest/n/mapi pa
  name: Kwai for Business Marketing API
  slug: kwai-for-business
- description: Kling AI (可灵) is Kuaishou Technology's generative video and image platform, launched in June 2024 and, by the company's own account, responsible for over 600 million generated videos and 30,000+ enter
  name: Kling AI API
  slug: kling-ai
- baseURL: https://open.kuaishou.com
  baseurl_source: declared
  description: Kuaishou API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Kuaishou API
  slug: kuaishou-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/kuaishou/rules/kuaishou-rules.yml
  title: ''
  type: Spectral
  url: rules/kuaishou-rules.yml
- group: design
  href: https://artifacts.apis.io/kuaishou/json-ld/kuaishou-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kuaishou-context.jsonld
- group: design
  href: https://artifacts.apis.io/kuaishou/vocabulary/kuaishou-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kuaishou-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kuaishou/data-model/kuaishou-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kuaishou-data-model.yml
- group: other
  href: https://artifacts.apis.io/kuaishou/hosts/kuaishou-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kuaishou-hosts.yml
- group: build
  href: https://artifacts.apis.io/kuaishou/integrations/kuaishou-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kuaishou-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kuaishou/vendors/kuaishou-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kuaishou-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kuaishou/security/kuaishou-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kuaishou-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kuaishou.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.kuaishou.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kwai
- group: operate
  title: ''
  type: Support
  url: https://www.kuaishou.com/about/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.kuaishou.com/help/feedback
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kuaishou.com/about/policy?tab=protocol
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kuaishou.com/about/policy?tab=privacy
- group: auth
  href: https://artifacts.apis.io/kuaishou/authentication/kuaishou-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kuaishou-authentication.yml
- group: design
  href: https://artifacts.apis.io/kuaishou/errors/kuaishou-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kuaishou-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kuaishou/conventions/kuaishou-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kuaishou-conventions.yml
- group: design
  href: https://artifacts.apis.io/kuaishou/conformance/kuaishou-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kuaishou-conformance.yml
- group: build
  href: https://artifacts.apis.io/kuaishou/packages/kuaishou-packages.yml
  title: ''
  type: Packages
  url: packages/kuaishou-packages.yml
- group: build
  href: https://artifacts.apis.io/kuaishou/packages/kuaishou-packages.yml
  title: ''
  type: SDKs
  url: packages/kuaishou-packages.yml
- group: agent
  href: https://artifacts.apis.io/kuaishou/well-known/kuaishou-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kuaishou-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kuaishou/mcp/kuaishou-kling-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kuaishou-kling-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kuaishou/mcp/kuaishou-kling-cn-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kuaishou-kling-cn-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kuaishou/scopes/kuaishou-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kuaishou-scopes.yml
- group: build
  href: https://artifacts.apis.io/kuaishou/cli/kuaishou-cli.yml
  title: ''
  type: CLI
  url: cli/kuaishou-cli.yml
- group: design
  href: https://artifacts.apis.io/kuaishou/components/kuaishou-components.yml
  title: ''
  type: Components
  url: components/kuaishou-components.yml
- group: commercial
  href: https://artifacts.apis.io/kuaishou/plans/kuaishou-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kuaishou-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kuaishou/rate-limits/kuaishou-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kuaishou-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kuaishou/lifecycle/kuaishou-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kuaishou-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kuaishou/changelog/kuaishou-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kuaishou-changelog.yml
- group: docs
  title: ''
  type: Documentation
  url: https://open.kuaishou.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://open.kuaishou.com/docs/develop/server/code2Session.html
- group: start
  title: ''
  type: GettingStarted
  url: https://open.kuaishou.com/docs/introduction/quickStartGuide/quickStart.html
- group: commercial
  title: ''
  type: Pricing
  url: https://kling.ai/dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://kling.ai/blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 302
    url: https://www.kuaishou.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 'Kuaishou Technology (快手) is a Beijing-based short-video and live-streaming platform operating Kuaishou in mainland China and Kwai internationally, spanning short video, live commerce, local services and online marketing. Its developer surface is split across two public properties: the Kuaishou Open Platform (open.kuaishou.com), which exposes an OAuth 2.0 authorization-code flow and a JSON Open API for third-party apps, mini programs and merchant integrations; and Kwai for Business (developers.kwai.com), the international marketing/advertising API used by advertisers and measurement partners. A third and markedly more open surface is Kling AI (kling.ai), Kuaishou''s generative video and image platform, which ships an asynchronous REST API, an official CLI, a hosted MCP server with published OAuth scopes, and the only llms.txt Kuaishou serves anywhere. Kuaishou also publishes open source under the Kwai GitHub organization. The Open Platform console and the Kwai for Business portal
  are JavaScript single-page applications, largely Chinese-language and gated behind developer registration, but the mini-program documentation subtree at open.kuaishou.com/docs is server-rendered and publicly readable, so this profile records endpoints and pages verified by live HTTP probe or read from that subtree.'
image: https://s2-11031.kwimgs.com/kos/nlav11031/assets/favicon.ico
json_schemas:
- name: PostOauth2MpCode2SessionResponse
  property_count: 3
  slug: kuaishou-post-oauth2-mp-code2-session-response
jsonld:
- class_count: 1
  name: Kuaishou Context
  property_count: 3
  slug: kuaishou-context
layout: provider
mcp_servers:
- description: Official Kling AI hosted MCP service, Global region (kling.ai). OAuth sign-in with a Global Kling account; generation consumes that account's credits. Accounts, authorizations, credits and task IDs ar
  name: Kling AI MCP Server
  slug: kling-ai-mcp-server
- description: Official Kling AI hosted MCP service, China region (klingai.com). OAuth sign-in with a China Kling account; generation consumes that account's credits. Accounts, authorizations, credits and task IDs a
  name: Kling AI MCP Server (China)
  slug: kling-ai-mcp-server-china
modified: '2026-11-27'
name: Kuaishou
nav: Providers
network: true
overview: 'Kuaishou is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Social, Video, and Short Video.


  The Kuaishou catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kuaishou''s developer surface includes support, authentication, CLI, changelog, documentation, API reference, getting-started guide, and 29 more developer resources.'
plans:
- name: Kuaishou Plans Pricing
  plan_count: 9
  slug: kuaishou-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Kuaishou Rate Limits
  slug: kuaishou-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Kuaishou API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: kuaishou-rules
scopes:
- name: Kuaishou Scopes
  scope_count: 3
  slug: kuaishou-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 17.9
      score: 26.0
      weight: 0.15
    base: 45.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.75
  coverage:
    artifact_dirs: 31
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 72.1
    discoverability: 80.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 46.7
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kuaishou/kuaishou-2026-07-25T224317.png
security:
- kind: authentication
  name: Kuaishou Authentication
  slug: kuaishou-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Kuaishou Domain Security
  slug: kuaishou-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 1
skills:
- name: kling-generate-and-poll
  slug: kuaishou-kling-generate-and-poll
  url: https://artifacts.apis.io/kuaishou/skills/kuaishou-kling-generate-and-poll.md
slug: kuaishou
tags:
- Company
- Consumer
- Social
- Video
- Short Video
- Live Streaming
- Advertising
- Marketing
- Social Media
- Content
- China
- Artificial Intelligence
- Generative AI
- Machine Learning
- MCP
website: https://www.kuaishou.com/
---
