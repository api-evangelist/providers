---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Aident Loadout provides an API platform for third‑party app integration.
  name: Loadout API
  slug: loadout-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/aident/authentication/aident-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aident-authentication.yml
- group: agent
  href: https://artifacts.apis.io/aident/llms/aident-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aident-llms.txt
- group: other
  href: https://artifacts.apis.io/aident/a2a/aident-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aident-a2a.yml
- group: agent
  href: https://artifacts.apis.io/aident/mcp/aident-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aident-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aident/well-known/aident-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aident-well-known.yml
- group: other
  href: https://artifacts.apis.io/aident/hosts/aident-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aident-hosts.yml
- group: other
  href: https://artifacts.apis.io/aident/vendors/aident-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aident-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loadout.aident.ai/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://aident.ai/skills/signup-flow-cro-4af1168c-a99d-511d-bb6a-2a32f9d575b4
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loadout.aident.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://aident.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aident-AI
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aident.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://aident.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aident.ai/loadout/setup-agents
- group: auth
  href: https://artifacts.apis.io/aident/security/aident-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aident-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aident.ai
- group: docs
  title: ''
  type: Documentation
  url: https://loadout.aident.ai/mcp
- group: commercial
  href: https://artifacts.apis.io/aident/terms/aident-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aident-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aident/privacy/aident-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aident-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aident/eligibility/aident-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aident-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aident/data-license/aident-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aident-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aident-ai/aident-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aident-ai/create-loadout-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aident-ai/aident-codex-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aident-ai/yunda-profiles-google-sheet
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.aident.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.aident.ai/.well-known/skills/index.json
coverage:
  checked: '2026-10-05'
  detail: MCP endpoint requires authentication (401 Unauthorized)
  evidence:
  - status: 401
    url: https://loadout.aident.ai/mcp
  reason: partner-login
  state: gated
created: '2026-10-05'
description: Aident Loadout provides a unified gateway for AI agents to securely access over 1,000 third‑party applications. Users connect each app once, then agents can invoke actions across services without handling raw credentials. The platform offers built‑in skills, balance management, and a dashboard for monitoring usage, aiming to simplify AI‑driven workflows in enterprise and developer contexts.
image: https://aident.ai/assets/loadout/hero-ui@2x.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.aident.ai.
  name: Aident Loadout MCP Server
  slug: aident-mcp-yml
modified: '2026-10-05'
name: Aident Loadout
nav: Providers
network: true
overview: 'Aident Loadout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Integration, Automation, and Platform.


  Aident Loadout''s developer surface includes authentication, signup flow, pricing, changelog, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 26.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.07
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 66.7
    operational_transparency: 19.0
  previous_composite: 26.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aident/aident-2026-11-03T120458.png
security:
- kind: authentication
  name: Aident Loadout Authentication
  slug: aident-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aident Loadout Domain Security
  slug: aident-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aident
tags:
- Company
- Artificial Intelligence
- Integration
- Automation
- Platform
website: https://aident.ai
---
