---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Intandem Agentic Access
  operation_count: 2
  slug: getintandem-io-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: OAuth 2.1 (PKCE S256) or personal access token protected Model Context Protocol server for an Intandem customer workspace -- company profile, matched opportunities, recompete and award history, solici
  name: Intandem Authenticated Company Workspace MCP
  slug: workspace-mcp
- baseURL: https://www.getintandem.io
  baseurl_source: declared
  description: The Mcp API from Intandem, for mcp.
  name: Intandem MCP API
  slug: getintandem-io-mcp-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/getintandem-io/agentic-access/getintandem-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getintandem-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getintandem-io/rate-limits/getintandem-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getintandem-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getintandem-io/plans/getintandem-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getintandem-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getintandem-io/rules/getintandem-io-rules.yml
  title: ''
  type: Spectral
  url: rules/getintandem-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/getintandem-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getintandem-io/components/getintandem-io-components.yml
  title: ''
  type: Components
  url: components/getintandem-io-components.yml
- group: build
  href: https://artifacts.apis.io/getintandem-io/cli/getintandem-io-cli.yml
  title: ''
  type: CLI
  url: cli/getintandem-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/getintandem-io/changelog/getintandem-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getintandem-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/getintandem-io/conventions/getintandem-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getintandem-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/getintandem-io/conventions/getintandem-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getintandem-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getintandem-io/authentication/getintandem-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getintandem-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getintandem-io/scopes/getintandem-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getintandem-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/getintandem-io/lifecycle/getintandem-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getintandem-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getintandem-io/conformance/getintandem-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getintandem-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getintandem-io/llms/getintandem-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getintandem-io-llms.txt
- group: build
  href: https://artifacts.apis.io/getintandem-io/mcp/getintandem-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/getintandem-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getintandem-io/mcp/getintandem-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getintandem-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getintandem-io/well-known/getintandem-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getintandem-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getintandem-io/hosts/getintandem-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getintandem-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/getintandem-io/vendors/getintandem-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getintandem-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/getintandem-io/packages/getintandem-io-packages.yml
  title: ''
  type: SDKs
  url: packages/getintandem-io-packages.yml
- group: build
  href: https://artifacts.apis.io/getintandem-io/packages/getintandem-io-packages.yml
  title: ''
  type: Packages
  url: packages/getintandem-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://contracts.getintandem.io/onboarding?plan=unified
- group: docs
  title: ''
  type: APIReference
  url: https://www.getintandem.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/getintandem-io/security/getintandem-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getintandem-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getintandem.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.getintandem.io/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://www.getintandem.io/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.getintandem.io/releases
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/steve-in-tandem/govcon-mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getintandem.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getintandem.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.getintandem.io/contact
- group: company
  title: ''
  type: About
  url: https://www.getintandem.io/about
- group: start
  title: ''
  type: Login
  url: https://contracts.getintandem.io/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.getintandem.io/privacy-policy
created: '2026-12-25'
description: Intandem (InTandem LLC, San Antonio, Texas) is a B2G contract intelligence platform for SBA-certified small businesses that scans federal (SAM.gov, USASpending), state and local SLED solicitations, ranks them with its Tandy AI analyst, and adds teaming matchmaking and a bid workspace. It publishes a free, keyless remote Model Context Protocol server and an OpenAPI 3.1 description for US government contracting and FAR reference lookups (NAICS, PSC and NIGP crosswalks, procurement portals, SBA set-aside rules, glossary and playbooks), plus an OAuth 2.1 authenticated workspace MCP server, an npm stdio package and a Python SDK.
image: https://www.getintandem.io/og-image.jpg?v=5
layout: provider
mcp_servers:
- description: Remote MCP server at www.getintandem.io.
  name: Intandem GovCon MCP servers
  slug: intandem-govcon-mcp-servers
modified: '2026-12-25'
name: Intandem
nav: Providers
network: true
overview: 'Intandem publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including MCP API, and 1 more. Tagged areas include Company, Government Contracting, Procurement, Federal Acquisition Regulation, and MCP.


  The Intandem catalog on APIs.io includes 1 Spectral governance ruleset.


  Intandem''s developer surface includes CLI, changelog, authentication, getting-started guide, API reference, documentation, support, and 29 more developer resources.'
plans:
- name: Intandem Plans Pricing
  plan_count: 3
  slug: getintandem-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Intandem Rate Limits
  slug: getintandem-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Intandem API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: getintandem-io-rules
scopes:
- name: Intandem Scopes
  scope_count: 3
  slug: getintandem-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 13.3
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.93
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 38.1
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Intandem Authentication
  slug: getintandem-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Intandem Domain Security
  slug: getintandem-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: govcon-reference-lookup
  slug: getintandem-io-govcon-reference-lookup
  url: https://artifacts.apis.io/getintandem-io/skills/getintandem-io-govcon-reference-lookup.md
slug: getintandem-io
tags:
- Company
- Government Contracting
- Procurement
- Federal Acquisition Regulation
- MCP
- Small Business
- Public Sector
website: https://www.getintandem.io/
---
