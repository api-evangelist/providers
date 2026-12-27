---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Reforge Launch delivers feature flags, live configuration, dynamic log levels, and experiments through first-party SDKs and a CLI. SDKs fetch configuration from a global delivery network and evaluate '
  name: Reforge Launch
  slug: reforge-launch
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/reforge/security/reforge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reforge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reforge.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.reforge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reforge.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reforge.com/docs/tutorials/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReforgeHQ
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reforge.com/
- group: company
  title: ''
  type: Blog
  url: https://www.reforge.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reforge.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.reforge.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reforge.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reforge.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/reforge/packages/reforge-packages.yml
  title: ''
  type: Packages
  url: packages/reforge-packages.yml
- group: build
  href: https://artifacts.apis.io/reforge/packages/reforge-packages.yml
  title: ''
  type: SDKs
  url: packages/reforge-packages.yml
- group: build
  href: https://artifacts.apis.io/reforge/cli/reforge-cli.yml
  title: ''
  type: CLI
  url: cli/reforge-cli.yml
- group: agent
  href: https://artifacts.apis.io/reforge/mcp/reforge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reforge-mcp.yml
- group: auth
  href: https://artifacts.apis.io/reforge/authentication/reforge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reforge-authentication.yml
- group: design
  href: https://artifacts.apis.io/reforge/conventions/reforge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reforge-conventions.yml
- group: design
  href: https://artifacts.apis.io/reforge/lifecycle/reforge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reforge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reforge/conformance/reforge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reforge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reforge/llms/reforge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reforge-llms.txt
- group: commercial
  href: https://artifacts.apis.io/reforge/terms/reforge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reforge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reforge/privacy/reforge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reforge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reforge/eligibility/reforge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reforge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reforge/ai-preferences/reforge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reforge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reforge/data-license/reforge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reforge-data-license.yml
created: '2026-07-17'
description: Reforge is the company behind Reforge Launch, a developer platform for feature flags, live configuration, dynamic log levels, and experimentation delivered as a service (the product formerly known as Prefab). Applications integrate Reforge through first-party SDKs for Node, JavaScript, React, Python, Ruby, Go, and Java plus a command-line interface, evaluating flags and configuration against user context with server- and client-side SDK keys. Configuration is delivered over a global content network (primary/secondary.reforge.com) with server-sent events and polling for real-time updates, while telemetry flows to api.reforge.com. Reforge is backed by a16z and Insight Partners.
image: https://avatars.githubusercontent.com/u/24498216?v=4
layout: provider
mcp_servers:
- description: 'The Reforge CLI ships an MCP server that connects an AI assistant to a Reforge workspace. `reforge mcp` configures the server for a supported editor/assistant (e.g. Claude Code, Codeium), letting the '
  name: Reforge MCP Server
  slug: reforge
modified: '2026-07-21'
name: Reforge
nav: Providers
network: true
overview: 'Reforge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Feature Flags, Feature Management, Dynamic Configuration, and Live Config.


  Reforge''s developer surface includes documentation, getting-started guide, engineering blog, pricing, CLI, authentication, and 20 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 32.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 71.7
    operational_transparency: 16.7
  previous_composite: 32.7
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reforge/reforge-2026-09-02T153231.png
security:
- kind: authentication
  name: Reforge Authentication
  slug: reforge-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Reforge Domain Security
  slug: reforge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reforge
tags:
- Company
- Feature Flags
- Feature Management
- Dynamic Configuration
- Live Config
- Experimentation
- Developer Tools
- SDK
- Observability
website: https://www.reforge.com/
---
