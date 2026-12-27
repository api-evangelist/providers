---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: JustAI's developer API for sending customer data into the platform. POST /api/identify/{org_slug} creates or updates one customer profile (202), POST /api/track/{org_slug} records one customer event (
  name: JustAI Ingest API (Identify, Track, Profiles)
  slug: justai-ingest-api
- description: Manages catalogs and catalog items used in JustAI content (list, create and delete catalogs; list, create, read, update and delete items; read field mappings) under /api/catalogs. The docs state it ru
  name: JustAI Catalogs API
  slug: justai-catalogs-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/justai/rate-limits/justai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/justai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/justai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/justai/conventions/justai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/justai-conventions.yml
- group: design
  href: https://artifacts.apis.io/justai/conventions/justai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/justai-conventions.yml
- group: start
  href: https://artifacts.apis.io/justai/sandbox/justai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/justai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/justai/authentication/justai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/justai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/justai/scopes/justai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/justai-scopes.yml
- group: design
  href: https://artifacts.apis.io/justai/lifecycle/justai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/justai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/justai/errors/justai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/justai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/justai/errors/justai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/justai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/justai/conformance/justai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/justai/llms/justai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justai-llms.txt
- group: agent
  href: https://artifacts.apis.io/justai/mcp/justai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/justai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/justai/well-known/justai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justai-well-known.yml
- group: other
  href: https://artifacts.apis.io/justai/hosts/justai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justai-hosts.yml
- group: build
  href: https://artifacts.apis.io/justai/integrations/justai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/justai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/justai/vendors/justai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justai-vendors.yml
- group: build
  href: https://artifacts.apis.io/justai/packages/justai-packages.yml
  title: ''
  type: SDKs
  url: packages/justai-packages.yml
- group: build
  href: https://artifacts.apis.io/justai/packages/justai-packages.yml
  title: ''
  type: Packages
  url: packages/justai-packages.yml
- group: auth
  href: https://artifacts.apis.io/justai/security/justai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getjust.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getjust.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getjust.ai/reference/track/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getjust.ai/get-started/quickstart/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.getjust.ai/help/faq/
- group: company
  title: ''
  type: Blog
  url: https://getjust.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getjust.ai/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/getjustai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getjustai/
created: '2026-12-17'
description: JustAI (getjust.ai) is a San Francisco-based, Y Combinator-backed (W24) full-stack AI marketing platform that uses AI agents to plan, create, test, deliver and measure lifecycle marketing across email, push and SMS, with revenue at the center. Founded by Neha Mittal and Jeff Hara, it connects to customer data sources and email service providers such as Braze, Iterable, Klaviyo, Customer.io and HubSpot, and documents a developer API (Track, Identify and Profiles) for sending customer events and profile data into the platform.
image: https://media.getjust.ai/images/og-image.jpg
layout: provider
mcp_servers:
- description: JustAI's official hosted remote MCP server. It connects an AI assistant (Claude, Claude Code, Codex or any remote-MCP client with OAuth sign-in) to one environment of a JustAI organization so it can p
  name: JustAI MCP Server (justai-platform)
  slug: justai-mcp-server-justai-platform
modified: '2026-12-17'
name: JustAI
nav: Providers
network: true
overview: 'JustAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Marketing Automation, and Lifecycle Marketing.


  JustAI''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 23 more developer resources.'
plans:
- name: JustAI Plans Pricing
  plan_count: 0
  slug: justai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: JustAI Rate Limits
  slug: justai-rate-limits
scopes:
- name: JustAI Scopes
  scope_count: 6
  slug: justai-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 20.4
      score: 19.8
      weight: 0.15
    base: 27.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.24
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.1
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: JustAI Authentication
  slug: justai-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: JustAI Domain Security
  slug: justai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 6
skills:
- name: audience-analysis
  slug: audience-analysis
- name: campaign-brief
  slug: campaign-brief
- name: campaign-report
  slug: campaign-report
- name: competitive-brief
  slug: competitive-brief
- name: content-review
  slug: content-review
- name: deploy-campaign
  slug: deploy-campaign
slug: justai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Marketing Automation
- Lifecycle Marketing
- Email
- SMS
- Push Notifications
- Personalization
website: https://getjust.ai
---
