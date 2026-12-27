---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CatCasa Agentic Access
  operation_count: 8
  slug: catcasa-io-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://catcasa.io
  baseurl_source: declared
  description: The Agent API from CatCasa, for agent.
  name: CatCasa Agent API
  slug: catcasa-io-agent-api
artifact_total: 11
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://catcasa.io/api/agent/v1/mcp
- group: agent
  href: https://artifacts.apis.io/catcasa-io/agentic-access/catcasa-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/catcasa-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/catcasa-io/plans/catcasa-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/catcasa-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/catcasa-io/rules/catcasa-io-rules.yml
  title: ''
  type: Spectral
  url: rules/catcasa-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/catcasa-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/catcasa-io/conventions/catcasa-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/catcasa-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/catcasa-io/scopes/catcasa-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/catcasa-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/catcasa-io/lifecycle/catcasa-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/catcasa-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/catcasa-io/errors/catcasa-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/catcasa-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/catcasa-io/conformance/catcasa-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/catcasa-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/catcasa-io/overlays/catcasa-io-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/catcasa-io-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/catcasa-io/llms/catcasa-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catcasa-io-llms.txt
- group: build
  href: https://artifacts.apis.io/catcasa-io/mcp/catcasa-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/catcasa-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/catcasa-io/well-known/catcasa-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/catcasa-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/catcasa-io/hosts/catcasa-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/catcasa-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/catcasa-io/integrations/catcasa-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/catcasa-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/catcasa-io/authentication/catcasa-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/catcasa-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/catcasa-io/security/catcasa-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catcasa-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catcasa.io/
- group: company
  title: ''
  type: About
  url: https://catcasa.io/en/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://catcasa.io/api/agent/v1
- group: start
  title: ''
  type: GettingStarted
  url: https://catcasa.io/ai?lang=en
- group: docs
  title: ''
  type: Documentation
  url: https://catcasa.io/guides
- group: agent
  title: ''
  type: LLMsTxt
  url: https://catcasa.io/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://catcasa.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://catcasa.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/catcasa/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/CatCasaX
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/gb/app/cat-casa/id6840366317
created: '2026-12-24'
description: CatCasa (catcasa.io; the iPhone and iPad app is called Cat Casa) is a rental search platform for European cities and Tokyo. Renters use it to compare public rooms, studios and apartments for short and long stays by budget, length of stay, location and commute time, with campus and metro-line searches in cities such as Milan and Paris. It also publishes housing guides and dated asking-rent data. Developers and AI assistants can reach it through an agent API with an OpenAPI description and a remote MCP endpoint (Streamable HTTP, OAuth with dynamic client registration). Search and availability tools there require a CatCasa account.
image: https://catcasa.io/icons/cat-casa-192.png
layout: provider
mcp_servers:
- description: ''
  name: CatCasa MCP Server
  slug: mcp
modified: '2026-12-24'
name: CatCasa
nav: Providers
network: true
overview: 'CatCasa publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Company, Real Estate, Rentals, Housing, and Student Housing.


  The CatCasa catalog on APIs.io includes 1 Spectral governance ruleset.


  CatCasa''s developer surface includes authentication, getting-started guide, documentation, support, and 25 more developer resources.'
plans:
- name: CatCasa Plans Pricing
  plan_count: 1
  slug: catcasa-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: CatCasa Rate Limits
  slug: catcasa-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: CatCasa API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: catcasa-io-rules
scopes:
- name: CatCasa Scopes
  scope_count: 1
  slug: catcasa-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 18.4
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.95
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 54.1
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 0.0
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
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CatCasa Authentication
  slug: catcasa-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: CatCasa Domain Security
  slug: catcasa-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: find-a-long-stay-rental
  slug: catcasa-io-find-a-long-stay-rental
  url: https://artifacts.apis.io/catcasa-io/skills/catcasa-io-find-a-long-stay-rental.md
- name: plan-a-short-stay
  slug: catcasa-io-plan-a-short-stay
  url: https://artifacts.apis.io/catcasa-io/skills/catcasa-io-plan-a-short-stay.md
slug: catcasa-io
tags:
- Company
- Real Estate
- Rentals
- Housing
- Student Housing
- Travel
- Search
- MCP
- AI Agents
website: https://catcasa.io/
---
