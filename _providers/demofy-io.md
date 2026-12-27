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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Demofy Agentic Access
  operation_count: 5
  slug: demofy-io-agentic-access
  summary_line: 5 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.demofy.io
  baseurl_source: declared
  description: The Jobs API from Demofy, for jobs.
  name: Demofy Jobs API
  slug: demofy-io-jobs-api
- baseURL: https://app.demofy.io
  baseurl_source: declared
  description: The Voices API from Demofy, for voices.
  name: Demofy Voices API
  slug: demofy-io-voices-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/demofy-io/agentic-access/demofy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/demofy-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/demofy-io/rate-limits/demofy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/demofy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/demofy-io/plans/demofy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/demofy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/demofy-io/rules/demofy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/demofy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/demofy-io/json-ld/demofy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/demofy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/demofy-io/vocabulary/demofy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/demofy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/demofy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/demofy-io/data-model/demofy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/demofy-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/demofy-io/components/demofy-io-components.yml
  title: ''
  type: Components
  url: components/demofy-io-components.yml
- group: operate
  href: https://artifacts.apis.io/demofy-io/changelog/demofy-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/demofy-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/demofy-io/conventions/demofy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demofy-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/demofy-io/security/demofy-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/demofy-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/demofy-io/scopes/demofy-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/demofy-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/demofy-io/lifecycle/demofy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demofy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/demofy-io/errors/demofy-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/demofy-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/demofy-io/errors/demofy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/demofy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/demofy-io/conformance/demofy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demofy-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/demofy-io/overlays/demofy-io-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demofy-io-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/demofy-io/llms/demofy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demofy-io-llms.txt
- group: build
  href: https://artifacts.apis.io/demofy-io/mcp/demofy-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/demofy-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/demofy-io/mcp/demofy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/demofy-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/demofy-io/well-known/demofy-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/demofy-io-security.txt
- group: auth
  href: https://artifacts.apis.io/demofy-io/well-known/demofy-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/demofy-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/demofy-io/well-known/demofy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/demofy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/demofy-io/hosts/demofy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/demofy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/demofy-io/integrations/demofy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/demofy-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/demofy-io/vendors/demofy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/demofy-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/demofy-io/packages/demofy-io-packages.yml
  title: ''
  type: SDKs
  url: packages/demofy-io-packages.yml
- group: build
  href: https://artifacts.apis.io/demofy-io/packages/demofy-io-packages.yml
  title: ''
  type: Packages
  url: packages/demofy-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/demofy-io/authentication/demofy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/demofy-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://demofy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://demofy.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://demofy.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://demofy.io/docs/your-first-demo
- group: operate
  title: ''
  type: Support
  url: https://demofy.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://demofy.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://demofy.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://demofy.io/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://demofy.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.demofy.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://demofy.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://demofy.io/privacy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/myPqSz9DFz
- group: auth
  href: https://artifacts.apis.io/demofy-io/security/demofy-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/demofy-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/demofy-io/security/demofy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demofy-io-domain-security.yml
created: '2026-12-24'
description: 'Demofy makes automated product demo videos: paste a URL and one line of intent, and Demofy films your web app into a narrated demo, including recording behind a login, then re-shoots it whenever the UI changes. It offers captions and guides, sharing and embedding, audience analytics, workspaces, an HTTP API and an MCP server with agent setup for Claude Code, Codex, Cursor and OpenCode. Demofy is operated by Devino Solutions (14930398 Canada Inc.).'
image: https://demofy.io/apple-icon.png?apple-icon.1b6ue1c8xwv8i.png
jsonld:
- class_count: 1
  name: Demofy Io Context
  property_count: 1
  slug: demofy-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.demofy.io requiring OAuth; 120 tools listed.
  name: Demofy MCP Server
  slug: demofy-mcp-server
modified: '2026-12-24'
name: Demofy
nav: Providers
network: true
overview: 'Demofy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Jobs API and Voices API. Tagged areas include Company, Product Demos, Video Generation, Screen Recording, and AI Agents.


  The Demofy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Demofy''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 38 more developer resources.'
plans:
- name: Demofy Plans Pricing
  plan_count: 2
  slug: demofy-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Demofy Rate Limits
  slug: demofy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Demofy API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: demofy-io-rules
scopes:
- name: Demofy Scopes
  scope_count: 10
  slug: demofy-io-scopes
  summary_line: 10 scopes
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.35
      facet: regulatory
      mean: 17.9
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.8
  coverage:
    artifact_dirs: 28
    catalog_earned: 63.8
    catalog_earned_first_party: 16.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 63.0
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 57.1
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
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Demofy Authentication
  slug: demofy-io-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Demofy Domain Security
  slug: demofy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Demofy Vulnerability Disclosure
  slug: demofy-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: create-a-demo-video
  slug: demofy-io-create-a-demo-video
  url: https://artifacts.apis.io/demofy-io/skills/demofy-io-create-a-demo-video.md
- name: replay-a-demoscript
  slug: demofy-io-replay-a-demoscript
  url: https://artifacts.apis.io/demofy-io/skills/demofy-io-replay-a-demoscript.md
- name: review-workspace-demos
  slug: demofy-io-review-workspace-demos
  url: https://artifacts.apis.io/demofy-io/skills/demofy-io-review-workspace-demos.md
slug: demofy-io
tags:
- Company
- Product Demos
- Video Generation
- Screen Recording
- AI Agents
- MCP
- Software-as-a-Service
- Marketing
website: https://demofy.io/
---
