---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Versine''s OpenID Connect provider. Platforms add it as an OIDC connection or verify its ID tokens directly: authorization code flow with PKCE S256 required, scopes openid email, client_secret_basic cl'
  name: Versine Identity (OpenID Connect)
  slug: versine-identity
- description: Remote Model Context Protocol server over the Versine documentation, advertised in the docs and llms.txt for AI clients such as Claude Code and Cursor. Streamable HTTP, no authentication; tools search
  name: Versine Docs MCP Server
  slug: versine-docs-mcp
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/versine/llms/versine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/versine-llms.txt
- group: build
  href: https://artifacts.apis.io/versine/integrations/versine-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/versine-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/versine/rate-limits/versine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/versine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/versine/plans/versine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/versine-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/versine/cli/versine-cli.yml
  title: ''
  type: CLI
  url: cli/versine-cli.yml
- group: design
  href: https://artifacts.apis.io/versine/conventions/versine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/versine-conventions.yml
- group: start
  href: https://artifacts.apis.io/versine/sandbox/versine-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/versine-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/versine/authentication/versine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/versine-authentication.yml
- group: design
  href: https://artifacts.apis.io/versine/lifecycle/versine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/versine-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/versine/errors/versine-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/versine-error-codes.yml
- group: design
  href: https://artifacts.apis.io/versine/conformance/versine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/versine-conformance.yml
- group: build
  href: https://artifacts.apis.io/versine/mcp/versine-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/versine-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/versine/mcp/versine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/versine-mcp.yml
- group: agent
  href: https://artifacts.apis.io/versine/well-known/versine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/versine-well-known.yml
- group: other
  href: https://artifacts.apis.io/versine/hosts/versine-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/versine-hosts.yml
- group: other
  href: https://artifacts.apis.io/versine/vendors/versine-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/versine-vendors.yml
- group: build
  href: https://artifacts.apis.io/versine/packages/versine-packages.yml
  title: ''
  type: SDKs
  url: packages/versine-packages.yml
- group: build
  href: https://artifacts.apis.io/versine/packages/versine-packages.yml
  title: ''
  type: Packages
  url: packages/versine-packages.yml
- group: company
  title: ''
  type: Website
  url: https://versine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://versine.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://versine.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://versine.com/docs/platform-toolkit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/versinehq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://versine.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://versine.com/legal/privacy
- group: company
  title: ''
  type: About
  url: https://versine.com/about
- group: operate
  title: ''
  type: Contact
  url: https://versine.cal.com/founders/30mins
- group: operate
  title: ''
  type: Support
  url: mailto:support@versine.com
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/versinehq
- group: other
  title: ''
  type: X
  url: https://x.com/VersineApp
- group: operate
  title: ''
  type: FAQ
  url: https://versine.com/docs/faq
- group: auth
  href: https://artifacts.apis.io/versine/security/versine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/versine-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://versine.com/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://versine.com/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://versine.com/legal/privacy
created: '2026-12-24'
description: 'Versine (Oversine, Inc., San Francisco; Y Combinator Fall 2026) is a sign-in service for AI agents: it lets an agent sign up for and sign in to a platform on behalf of its user with no human clicks. Versine acts as a standard OpenID Connect provider at id.versine.com; the agent runs the versine CLI (npx @versine/cli signup <domain>), proves its user through their existing GitHub sign-in or an emailed code, and the platform receives a signed ES256 ID token carrying a stable identity (sub idn_...) and a verified email, which it exchanges for an API key using the @versine/platform server toolkit. Platforms discover agents through /.well-known/versine, can add an agent sign-up button with a one-time browser code, or connect Versine to Clerk, Auth0, Supabase and other providers as an OIDC connection. The company''s earlier product, listed on its Y Combinator page, was an agent-first consumer payments app with a remote MCP server.'
image: https://versine.com/og/arctic-tundra.png
layout: provider
mcp_servers:
- description: Remote MCP server over the Versine documentation (Fern docs MCP), advertised in the docs page headers and llms.txt for AI clients such as Claude Code and Cursor.
  name: Versine Docs MCP Server
  slug: versine-docs-mcp-server
modified: '2026-12-24'
name: Versine
nav: Providers
network: true
overview: 'Versine is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Authentication, Identity, OpenID Connect, and Agent Sign-In.


  Versine''s developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, API reference, support, and 28 more developer resources.'
plans:
- name: Versine Plans Pricing
  plan_count: 1
  slug: versine-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Versine Rate Limits
  slug: versine-rate-limits
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 33.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Versine Authentication
  slug: versine-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Versine Domain Security
  slug: versine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: versine
tags:
- AI Agents
- Authentication
- Identity
- OpenID Connect
- Agent Sign-In
- Developer Tools
- CLI
- Security
website: https://versine.com/
---
