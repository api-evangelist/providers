---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Server-to-server ingest/tracking API for sending AI interactions, events, feedback signals, and user identity into Raindrop. Bearer write-key auth; authorized requests return 204. Project targeting vi
  name: Raindrop Ingest API
  slug: raindrop-ingest-api
- description: Read-only Query API for retrieving events, traces, signals, users, and conversations from Raindrop, including search, count, timeseries, and facets. Bearer query-key auth; rate limited (200 RPM, searc
  name: Raindrop Query API
  slug: raindrop-query-api
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://www.raindrop.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.raindrop.ai/docs/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://www.raindrop.ai/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://www.raindrop.ai/docs/query-api/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.raindrop.ai/docs/introduction
- group: auth
  href: https://artifacts.apis.io/raindrop/authentication/raindrop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/raindrop-authentication.yml
- group: build
  href: https://artifacts.apis.io/raindrop/packages/raindrop-packages.yml
  title: ''
  type: SDKs
  url: packages/raindrop-packages.yml
- group: build
  href: https://artifacts.apis.io/raindrop/cli/raindrop-cli.yml
  title: ''
  type: CLI
  url: cli/raindrop-cli.yml
- group: agent
  href: https://artifacts.apis.io/raindrop/mcp/raindrop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/raindrop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/raindrop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/raindrop/llms/raindrop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raindrop-llms.txt
- group: agent
  href: https://artifacts.apis.io/raindrop/well-known/raindrop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raindrop-well-known.yml
- group: auth
  href: https://artifacts.apis.io/raindrop/scopes/raindrop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/raindrop-scopes.yml
- group: design
  href: https://artifacts.apis.io/raindrop/conventions/raindrop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/raindrop-conventions.yml
- group: design
  href: https://artifacts.apis.io/raindrop/errors/raindrop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/raindrop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/raindrop/lifecycle/raindrop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/raindrop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/raindrop/conformance/raindrop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/raindrop-conformance.yml
- group: auth
  href: https://artifacts.apis.io/raindrop/security/raindrop-trust-center.yml
  title: ''
  type: Compliance
  url: security/raindrop-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/raindrop/security/raindrop-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/raindrop-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/raindrop/security/raindrop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raindrop-domain-security.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.raindrop.ai/docs/platform/alerts
- group: company
  title: ''
  type: Blog
  url: https://www.raindrop.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.raindrop.ai/docs/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/raindrop-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.raindrop.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://auth.raindrop.ai/en/signup
- group: start
  title: ''
  type: Login
  url: https://app.raindrop.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.raindrop.ai/docs/security/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raindrop.ai/docs/security/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/raindrop/terms/raindrop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raindrop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raindrop/privacy/raindrop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raindrop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/raindrop/compliance/raindrop-compliance.yml
  title: ''
  type: Attestations
  url: compliance/raindrop-compliance.yml
- group: other
  href: https://artifacts.apis.io/raindrop/eligibility/raindrop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raindrop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/raindrop/ai-preferences/raindrop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/raindrop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/raindrop/data-license/raindrop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/raindrop-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/raindrop-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/raindrop-ai/ai-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/raindrop-ai/workshop
created: '2026-07-17'
description: Raindrop is the monitoring and observability platform for AI agents — a "Sentry for AI agents" that discovers silent agent failures in production. AI engineering teams use Raindrop to detect when agents fail, loop, hallucinate, or misbehave; run semantic and keyword Deep Search across millions of agent events; define custom behaviors to track in natural language; get Slack, email, and webhook alerts; inspect step-by-step traces to root-cause issues; and A/B test prompts, models, tool calls, and feature flags with Experiments. Raindrop ships first-party SDKs (TypeScript, Python, Go, Rust beta, Java beta, browser), an ingest HTTP API, a read-only Query API, a hosted MCP server, open-source Agent Skills, and the open-source Workshop local agent debugger. Founded in 2023 and headquartered in San Francisco, Raindrop raised a $15M seed led by Lightspeed Venture Partners in December 2025.
image: https://www.raindrop.ai/social.png
layout: provider
mcp_servers:
- description: Official hosted Raindrop MCP server — nothing to install. Query your Raindrop data directly from an AI coding assistant. Fronts the Raindrop Triage agent, which investigates traces and surfaces root-c
  name: Raindrop MCP Server
  slug: raindrop-mcp-server
modified: '2026-07-20'
name: Raindrop
nav: Providers
network: true
overview: 'Raindrop is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, Observability, and Monitoring.


  Raindrop''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, engineering blog, support, and 31 more developer resources.'
random_paper: 23
scopes:
- name: Raindrop Scopes
  scope_count: 3
  slug: raindrop-scopes
  summary_line: 3 scopes · authorization_code
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    base: 38.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.09
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 79.1
    discoverability: 71.7
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 41.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raindrop/raindrop-2026-09-02T152818.png
security:
- kind: authentication
  name: Raindrop Authentication
  slug: raindrop-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Raindrop Domain Security
  slug: raindrop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Raindrop Trust Center
  slug: raindrop-trust-center
  summary_line: SOC 2 Type II
skill_count: 2
skills:
- name: raindrop-investigate
  slug: raindrop-investigate
  url: https://artifacts.apis.io/raindrop/skills/raindrop-investigate.md
- name: raindrop-setup
  slug: raindrop-setup
  url: https://artifacts.apis.io/raindrop/skills/raindrop-setup.md
slug: raindrop
tags:
- Company
- Artificial Intelligence
- Agents
- Observability
- Monitoring
- LLMOps
- Developer Tools
- Tracing
website: https://www.raindrop.ai/
---
