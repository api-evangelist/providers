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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Ideario Agentic Access
  operation_count: 27
  slug: ideario-io-agentic-access
  summary_line: 27 operations · 18 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'Hosted MCP server for AI assistants on Plus and Pro: find an idea, read its write-up, start a new idea, or add to one. The user signs in to Ideario (OAuth) and chooses what the assistant may do.'
  name: Ideario MCP Server
  slug: ideario-mcp
- baseURL: https://app.ideario.io
  baseurl_source: declared
  description: The Collections API from Ideario, for collections.
  name: Ideario Collections API
  slug: ideario-io-collections-api
- baseURL: https://app.ideario.io
  baseurl_source: declared
  description: The Ideas API from Ideario, for ideas.
  name: Ideario Ideas API
  slug: ideario-io-ideas-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/ideario-io/agentic-access/ideario-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ideario-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ideario-io/rate-limits/ideario-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ideario-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ideario-io/plans/ideario-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ideario-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ideario-io/rules/ideario-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ideario-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ideario-io/json-ld/ideario-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ideario-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ideario-io/vocabulary/ideario-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ideario-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ideario-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ideario-io/data-model/ideario-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ideario-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ideario-io/changelog/ideario-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ideario-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ideario-io/conventions/ideario-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ideario-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ideario-io/conventions/ideario-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ideario-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ideario-io/scopes/ideario-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ideario-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/ideario-io/lifecycle/ideario-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ideario-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ideario-io/errors/ideario-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ideario-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ideario-io/conformance/ideario-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ideario-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ideario-io/overlays/ideario-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ideario-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ideario-io/llms/ideario-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ideario-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ideario-io/mcp/ideario-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ideario-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ideario-io/mcp/ideario-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ideario-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ideario-io/well-known/ideario-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ideario-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ideario-io/hosts/ideario-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ideario-io-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://ideario.io/security
- group: auth
  href: https://artifacts.apis.io/ideario-io/authentication/ideario-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ideario-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ideario-io/security/ideario-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ideario-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ideario.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ideario.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://ideario.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://ideario.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://ideario.io/help/how-ideario-works
- group: operate
  title: ''
  type: Support
  url: https://ideario.io/help
- group: company
  title: ''
  type: Blog
  url: https://ideario.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://ideario.io/blog/rss.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://ideario.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://ideario.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.ideario.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.ideario.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ideario.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ideario.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ideario.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://ideario.io/terms
created: '2026-12-25'
description: 'Ideario is a thinking-partner app from iVision Studios, LLC (Williamsburg, Virginia): you talk or type a rough idea, Ideario asks what matters and writes it up as a Living Document as you go, from first spark to a plan you can act on. On the Pro plan it offers a REST API (Bearer API keys) to read, create, organize, export and develop ideas, with streamed replies over server-sent events, and on Plus and Pro a hosted, OAuth-protected MCP server that lets AI assistants list, open, start and add to ideas.'
image: https://ideario.io/opengraph-image
json_schemas:
- name: IdeaSummary
  property_count: 16
  slug: ideario-io-idea-summary
jsonld:
- class_count: 2
  name: Ideario Io Context
  property_count: 18
  slug: ideario-io-context
layout: provider
mcp_servers:
- description: 'Ideario''s hosted MCP server lets an AI assistant list, open, start and add to the user''s ideas. Available on the Plus and Pro plans; the user signs in to Ideario and chooses what the assistant may do '
  name: Ideario MCP server
  slug: ideario-mcp-server
modified: '2026-12-25'
name: Ideario
nav: Providers
network: true
overview: 'Ideario publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Collections API, Ideas API, and 1 more. Tagged areas include Company, Ideas, Productivity, Writing, and Artificial Intelligence.


  The Ideario catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ideario''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 33 more developer resources.'
plans:
- name: Ideario Plans Pricing
  plan_count: 3
  slug: ideario-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Ideario Rate Limits
  slug: ideario-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Ideario API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 6
  slug: ideario-io-rules
scopes:
- name: Ideario Scopes
  scope_count: 3
  slug: ideario-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.66
  coverage:
    artifact_dirs: 27
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ideario Authentication
  slug: ideario-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Ideario Domain Security
  slug: ideario-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: develop-an-idea
  slug: ideario-io-develop-an-idea
  url: https://artifacts.apis.io/ideario-io/skills/ideario-io-develop-an-idea.md
- name: organize-and-export
  slug: ideario-io-organize-and-export
  url: https://artifacts.apis.io/ideario-io/skills/ideario-io-organize-and-export.md
- name: restore-a-version
  slug: ideario-io-restore-a-version
  url: https://artifacts.apis.io/ideario-io/skills/ideario-io-restore-a-version.md
slug: ideario-io
tags:
- Company
- Ideas
- Productivity
- Writing
- Artificial Intelligence
- MCP
- Note Taking
- Planning
website: https://ideario.io/
---
