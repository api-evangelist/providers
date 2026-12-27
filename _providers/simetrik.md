---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    mcp_server: verified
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Simetrik''s hosted remote Model Context Protocol server. An MCP client adds one URL and signs in with a Simetrik account over OAuth 2.1 (authorization code + PKCE, dynamic client registration) - there '
  name: Simetrik MCP Server
  slug: simetrik-mcp-server
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/simetrik/mcp/simetrik-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simetrik-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://simetrik.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.simetrik.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.simetrik.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.simetrik.com/cli/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.simetrik.com/cli/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://simetrik.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://simetrik.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simetrik-inc
- group: start
  title: ''
  type: SignUp
  url: https://simetrik.com/request-demo/
- group: start
  title: ''
  type: Login
  url: https://app.simetrik.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simetrik.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simetrik.com/privacy-notice/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.simetrik.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.simetrik.com/
- group: auth
  title: ''
  type: Compliance
  url: https://simetrik.com/security/
- group: auth
  title: ''
  type: Security
  url: https://simetrik.com/information-security-privacy-policy/
- group: operate
  href: https://artifacts.apis.io/simetrik/changelog/simetrik-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simetrik-changelog.yml
- group: build
  href: https://artifacts.apis.io/simetrik/cli/simetrik-cli.yml
  title: ''
  type: CLI
  url: cli/simetrik-cli.yml
- group: build
  href: https://artifacts.apis.io/simetrik/packages/simetrik-packages.yml
  title: ''
  type: Packages
  url: packages/simetrik-packages.yml
- group: agent
  href: https://artifacts.apis.io/simetrik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/simetrik/llms/simetrik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simetrik-llms.txt
- group: agent
  href: https://artifacts.apis.io/simetrik/well-known/simetrik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simetrik-well-known.yml
- group: design
  href: https://artifacts.apis.io/simetrik/conventions/simetrik-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simetrik-conventions.yml
- group: design
  href: https://artifacts.apis.io/simetrik/conventions/simetrik-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/simetrik-conventions.yml
- group: design
  href: https://artifacts.apis.io/simetrik/lifecycle/simetrik-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simetrik-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simetrik/errors/simetrik-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/simetrik-error-codes.yml
- group: design
  href: https://artifacts.apis.io/simetrik/conformance/simetrik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simetrik-conformance.yml
- group: auth
  href: https://artifacts.apis.io/simetrik/security/simetrik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simetrik-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/simetrik/plans/simetrik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simetrik-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simetrik/rate-limits/simetrik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simetrik-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/simetrik/privacy/simetrik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simetrik-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simetrik/compliance/simetrik-compliance.yml
  title: ''
  type: Attestations
  url: compliance/simetrik-compliance.yml
created: '2026-08-27'
description: 'Simetrik is an AI-powered financial control and reconciliation platform, founded in Bogota, Colombia, that sits underneath a company''s finance stack and reconciles transactions across payment gateways, banks, card networks, ERPs, internal ledgers and operational systems. The platform pairs a no-code reconciliation engine (native sources, segments, calculated columns, unions, joins, groups, standard and advanced reconciliations, sweeps, compensations, consolidations, opening records and data exports) with an Accounting Translator, an Operation Center, scheduling, alarms and approvals. Its developer surface is deliberately agent-first rather than REST-first: Simetrik publishes a cross-platform `simetrik` CLI, a versioned Claude Agent Skill bundle shipped in lockstep with that CLI, and a hosted remote MCP server at https://mcp.us.simetrik.com/mcp that an MCP client connects to with a single URL and an OAuth sign-in, with no API key to create or rotate. Customers are concentrated
  in payments and financial services: PSPs, acquirers, issuers, marketplaces, neobanks, banks and retailers.'
finops:
- has_sources: true
  method: derived
  name: Simetrik Finops
  primary_unit: ''
  service_category: ''
  slug: simetrik-finops
  template: true
image: https://simetrik.com/wp-content/uploads/2026/07/cropped-simetrik_logo-192x192.png
layout: provider
mcp_servers:
- description: Simetrik's first-party hosted MCP server. The provider's own framing is "connect Claude - or any MCP client - to Simetrik with one URL. No install, no terminal, no API key." The server acts as the sig
  name: Simetrik MCP Server
  slug: simetrik-mcp-server
modified: '2026-08-27'
name: Simetrik
nav: Providers
network: true
overview: 'Simetrik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reconciliation, Financial Operations, Payments, and Accounting.


  Simetrik''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 26 more developer resources.'
plans:
- name: Simetrik Plans Pricing
  plan_count: 0
  slug: simetrik-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Simetrik Rate Limits
  slug: simetrik-rate-limits
scopes:
- name: Simetrik Scopes
  scope_count: 3
  slug: simetrik-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 19.5
      score: 34.9
      weight: 0.15
    base: 43.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.48
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 45.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simetrik/simetrik-2026-09-02T155523.png
security:
- kind: authentication
  name: Simetrik Authentication
  slug: simetrik-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Simetrik Domain Security
  slug: simetrik-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: Simetrik Trust Center
  slug: simetrik-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27701, ISO/IEC 27018, SOC 1 Type 2, SOC 2 Type 2, SOC 3, PCI DSS
skill_count: 1
skills:
- name: simetrik-cli
  slug: simetrik-cli-operator
  url: https://artifacts.apis.io/simetrik/skills/simetrik-cli-operator.md
slug: simetrik
tags:
- Company
- Reconciliation
- Financial Operations
- Payments
- Accounting
- Fintech
- Financial Close
- Data Integration
- Agents
- MCP
- Latin America
website: https://simetrik.com/
---
