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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: GISDB Agentic Access
  operation_count: 11
  slug: gisdb-io-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) exposing public research tools without sign-in and OAuth-scoped tools for saved searches, checkout, orders, billing and lead updates.
  name: GISDB MCP Server
  slug: gisdb-mcp-server
- baseURL: https://gisdb.io
  baseurl_source: declared
  description: The Gisdb API from GISDB, for gisdb.
  name: GISDB Gisdb API
  slug: gisdb-io-gisdb-api
- baseURL: https://gisdb.io
  baseurl_source: declared
  description: The Mcp API from GISDB, for mcp.
  name: GISDB MCP API
  slug: gisdb-io-mcp-api
- baseURL: https://gisdb.io
  baseurl_source: declared
  description: The Oauth API from GISDB, for oauth.
  name: GISDB OAuth API
  slug: gisdb-io-oauth-api
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/gisdb-io/well-known/gisdb-io-untax-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gisdb-io-untax-security.txt
- group: agent
  href: https://artifacts.apis.io/gisdb-io/agentic-access/gisdb-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gisdb-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gisdb-io/rules/gisdb-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gisdb-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/gisdb-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/gisdb-io/changelog/gisdb-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gisdb-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/gisdb-io/conventions/gisdb-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gisdb-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/gisdb-io/conventions/gisdb-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gisdb-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://untax.io/privacy
- group: design
  href: https://artifacts.apis.io/gisdb-io/lifecycle/gisdb-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gisdb-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gisdb-io/errors/gisdb-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gisdb-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gisdb-io/conformance/gisdb-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gisdb-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gisdb-io/llms/gisdb-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gisdb-io-llms.txt
- group: other
  href: https://artifacts.apis.io/gisdb-io/a2a/gisdb-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gisdb-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/gisdb-io/mcp/gisdb-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gisdb-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/gisdb-io/well-known/gisdb-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gisdb-io-security.txt
- group: agent
  href: https://artifacts.apis.io/gisdb-io/well-known/gisdb-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gisdb-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gisdb-io/hosts/gisdb-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gisdb-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gisdb-io/integrations/gisdb-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gisdb-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gisdb-io/vendors/gisdb-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gisdb-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gisdb-io/packages/gisdb-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gisdb-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gisdb-io/packages/gisdb-io-packages.yml
  title: ''
  type: Packages
  url: packages/gisdb-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://gisdb.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/gisdb-io/scopes/gisdb-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gisdb-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/gisdb-io/authentication/gisdb-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gisdb-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://gisdb.io/
- group: auth
  href: https://artifacts.apis.io/gisdb-io/security/gisdb-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gisdb-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gisdb-io/security/gisdb-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gisdb-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://gisdb.io/cad/guides
- group: docs
  title: MCP & API
  type: Documentation
  url: https://gisdb.io/cad/llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://gisdb.io/integrations/0.4.1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mooshee
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/mooshee/gisdb-mcp
- group: operate
  title: ''
  type: Support
  url: https://gisdb.io/support
- group: start
  title: ''
  type: Login
  url: https://gisdb.io/gisdb/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gisdb.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gisdb.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mooshworks/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCTyt2ydOqCp0IyqEM3DtmIg
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gisdb.io/privacy
created: '2026-12-24'
description: GISDB is a county property-records and property-leads service operated by Moosh Works LLC. It lets people and AI assistants search retained county property observations, parcels and recorded owner names, browse state and county data directories, buy county CSV records packages and recurring lead packages, and save and resume private searches. It publishes a public REST API described in OpenAPI 3.1 and a remote MCP server at gisdb.io/mcp with OAuth-scoped account tools, plus an llms.txt and a published agent skill.
image: https://gisdb.io/assets/og-gisdb.png
layout: provider
mcp_servers:
- description: Remote MCP server at gisdb.io requiring OAuth; 15 tools listed.
  name: GISDB MCP server
  slug: gisdb-mcp-server
modified: '2026-12-24'
name: GISDB
nav: Providers
network: true
overview: 'GISDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Gisdb API, MCP API, OAuth API, and 1 more. Tagged areas include Company, Property Records, Real Estate, GIS, and Leads.


  The GISDB catalog on APIs.io includes 1 Spectral governance ruleset.


  GISDB''s developer surface includes changelog, API reference, authentication, documentation, support, YouTube channel, and 33 more developer resources.'
plans:
- name: GISDB Plans Pricing
  plan_count: 0
  slug: gisdb-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: GISDB Rate Limits
  slug: gisdb-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: GISDB API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: gisdb-io-rules
scopes:
- name: GISDB Scopes
  scope_count: 4
  slug: gisdb-io-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.48
      facet: regulatory
      mean: 15.1
      score: 45.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 57.5
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GISDB Authentication
  slug: gisdb-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: GISDB Domain Security
  slug: gisdb-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GISDB Vulnerability Disclosure
  slug: gisdb-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: gisdb-county-lead-research
  slug: gisdb-io-county-lead-research
  url: https://artifacts.apis.io/gisdb-io/skills/gisdb-io-county-lead-research.md
- name: gisdb-records-package-purchase
  slug: gisdb-io-records-package-purchase
  url: https://artifacts.apis.io/gisdb-io/skills/gisdb-io-records-package-purchase.md
slug: gisdb-io
tags:
- Company
- Property Records
- Real Estate
- GIS
- Leads
- County Data
- MCP
website: https://gisdb.io/
---
