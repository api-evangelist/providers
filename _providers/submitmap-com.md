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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SubmitMap Agentic Access
  operation_count: 1
  slug: submitmap-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://submitmap.com
  baseurl_source: declared
  description: The Mcp API from SubmitMap — 1 operation(s) for mcp.
  name: SubmitMap MCP API
  slug: submitmap-com-mcp-api
artifact_total: 11
common:
- group: build
  href: https://artifacts.apis.io/submitmap-com/integrations/submitmap-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/submitmap-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/submitmap-com/agentic-access/submitmap-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/submitmap-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/submitmap-com/plans/submitmap-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/submitmap-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/submitmap-com/rules/submitmap-com-rules.yml
  title: ''
  type: Spectral
  url: rules/submitmap-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/submitmap-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/submitmap-com/conventions/submitmap-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/submitmap-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/submitmap-com/lifecycle/submitmap-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/submitmap-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/submitmap-com/errors/submitmap-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/submitmap-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/submitmap-com/conformance/submitmap-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/submitmap-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/submitmap-com/overlays/submitmap-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/submitmap-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/submitmap-com/llms/submitmap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/submitmap-com-llms.txt
- group: build
  href: https://artifacts.apis.io/submitmap-com/mcp/submitmap-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/submitmap-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/submitmap-com/mcp/submitmap-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/submitmap-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/submitmap-com/well-known/submitmap-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/submitmap-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/submitmap-com/hosts/submitmap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/submitmap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/submitmap-com/vendors/submitmap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/submitmap-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/submitmap-com/scopes/submitmap-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/submitmap-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/submitmap-com/authentication/submitmap-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/submitmap-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/submitmap-com/security/submitmap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/submitmap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://submitmap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://submitmap.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://submitmap.com/docs/setup/
- group: docs
  title: ''
  type: APIReference
  url: https://submitmap.com/docs/tools/
- group: company
  title: ''
  type: Blog
  url: https://submitmap.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://submitmap.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://submitmap.com/support/
- group: start
  title: ''
  type: Login
  url: https://submitmap.com/app/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://submitmap.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://submitmap.com/privacy/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://submitmap.com/.well-known/agent-skills/index.json
created: '2026-11-25'
description: SubmitMap (submitmap.com) is a directory of roughly 850 launch platforms and startup directories, with eligibility rules, submission steps and honest outcomes for each, so founders can see where a product qualifies before submitting. It also connects to AI agents over an MCP server, with documented MCP tools and static endpoints for agents, so an agent knows where a product qualifies, how each submission form is filled and what has been sent. Per its terms, SubmitMap is operated by one individual based in Poland.
image: https://submitmap.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at submitmap.com requiring OAuth; 11 tools listed.
  name: SubmitMap MCP Server
  slug: submitmap-mcp-server
modified: '2026-11-25'
name: SubmitMap
nav: Providers
network: true
overview: 'SubmitMap publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include Company, Startup Directories, Product Launch, Marketing, and MCP.


  The SubmitMap catalog on APIs.io includes 1 Spectral governance ruleset.


  SubmitMap''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: SubmitMap Plans Pricing
  plan_count: 5
  slug: submitmap-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: SubmitMap Rate Limits
  slug: submitmap-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SubmitMap API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: submitmap-com-rules
scopes:
- name: SubmitMap Scopes
  scope_count: 1
  slug: submitmap-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.45
  coverage:
    artifact_dirs: 25
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SubmitMap Authentication
  slug: submitmap-com-authentication
  summary_line: oauth2/http-bearer · 2 schemes
- kind: domain-security
  name: SubmitMap Domain Security
  slug: submitmap-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: submitmap-com-find-launch-platforms
  slug: submitmap-com-find-launch-platforms
  url: https://artifacts.apis.io/submitmap-com/skills/submitmap-com-find-launch-platforms.md
- name: submitmap-com-submit-and-track
  slug: submitmap-com-submit-and-track
  url: https://artifacts.apis.io/submitmap-com/skills/submitmap-com-submit-and-track.md
slug: submitmap-com
tags:
- Company
- Startup Directories
- Product Launch
- Marketing
- MCP
- AI Agents
- Software-as-a-Service
website: https://submitmap.com/
---
