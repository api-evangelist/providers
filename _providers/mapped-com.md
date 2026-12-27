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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Mapped API is a single GraphQL endpoint exposing every query, mutation and type of the Mapped building world model (70 queries, 99 mutations), authenticated with a Personal Access Token sent in th
  name: Mapped GraphQL API
  slug: mapped-graphql-api
- description: Hosted Mapped Model Context Protocol server with two tool sets - GraphQL generation and execution against the Mapped API, and Mapped ontology navigation. The endpoint answers anonymous tools/list with
  name: Mapped MCP Server
  slug: mapped-mcp-server
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/mapped-com/well-known/mapped-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mapped-com-status-security.txt
- group: commercial
  href: https://artifacts.apis.io/mapped-com/plans/mapped-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mapped-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mapped-com/changelog/mapped-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mapped-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/mapped-com/conventions/mapped-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mapped-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/mapped-com/sandbox/mapped-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mapped-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/mapped-com/authentication/mapped-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mapped-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mapped-com/scopes/mapped-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mapped-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/mapped-com/lifecycle/mapped-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mapped-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mapped-com/errors/mapped-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mapped-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mapped-com/conformance/mapped-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mapped-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mapped-com/llms/mapped-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapped-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mapped-com/mcp/mapped-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mapped-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mapped-com/well-known/mapped-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mapped-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mapped-com/hosts/mapped-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mapped-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/mapped-com/integrations/mapped-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mapped-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mapped-com/vendors/mapped-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mapped-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/mapped-com/packages/mapped-com-packages.yml
  title: ''
  type: SDKs
  url: packages/mapped-com-packages.yml
- group: build
  href: https://artifacts.apis.io/mapped-com/packages/mapped-com-packages.yml
  title: ''
  type: Packages
  url: packages/mapped-com-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.mapped.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mapped.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mapped.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mapped.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mapped.com/guides/platform/introduction
- group: operate
  title: ''
  type: Support
  url: https://support.mapped.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.mapped.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mapped.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mapped.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mapped
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mapped.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.mapped.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.mapped.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mapped.com/legal/CustomerAgreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mapped.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/mapped-com/security/mapped-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapped-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mapped-com/terms/mapped-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mapped-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mapped-com/privacy/mapped-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mapped-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mapped-com/eligibility/mapped-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mapped-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mapped-com/ai-preferences/mapped-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mapped-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mapped-com/data-license/mapped-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mapped-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mapped/agent-plugins
created: '2026-10-18'
description: Mapped turns any building's systems, sensors, and devices into a structured, real-time world model — the data foundation AI agents and applications need to understand and act on the physical world. Its platform normalizes building data through source and destination connectors and on-premises gateways into an ontology based on Brick, REC and Mapped classes, exposed through the Mapped GraphQL API and a Mapped MCP server for AI agents.
finops:
- has_sources: true
  method: derived
  name: Mapped Finops
  primary_unit: subscription
  service_category: ''
  slug: mapped-com-finops
  template: false
image: https://www.mapped.com/img/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mapped.com over streamable HTTP requiring an API key; 2 tools listed.
  name: Mapped MCP Server
  slug: mapped
modified: '2026-10-18'
name: Mapped
nav: Providers
network: true
overview: 'Mapped is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Buildings, IoT, GraphQL, and Data Integration.


  Mapped''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 33 more developer resources.'
plans:
- name: Mapped Plans Pricing
  plan_count: 6
  slug: mapped-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Mapped Rate Limits
  slug: mapped-com-rate-limits
scopes:
- name: Mapped Scopes
  scope_count: 9
  slug: mapped-com-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    base: 58.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.2
  coverage:
    artifact_dirs: 34
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 40.2
    developer_ergonomics: 76.0
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mapped-com/mapped-com-2026-11-03T135324.png
security:
- kind: authentication
  name: Mapped Authentication
  slug: mapped-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mapped Domain Security
  slug: mapped-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mapped-com
tags:
- Company
- Smart Buildings
- IoT
- GraphQL
- Data Integration
- Ontology
- Physical AI
- MCP
website: https://www.mapped.com
---
