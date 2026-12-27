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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Open Legal Data Agentic Access
  operation_count: 77
  slug: openlegaldata-io-agentic-access
  summary_line: 77 operations · 32 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets AI assistants search German court decisions and laws, read full texts in snippets, validate citations and follow the citation graph. It
  name: Open Legal Data MCP Server
  slug: open-legal-data-mcp-server
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Annotation Labels API from Open Legal Data, for annotation labels.
  name: Open Legal Data Annotation Labels API
  slug: openlegaldata-io-annotation-labels-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Case Annotations API from Open Legal Data, for case annotations.
  name: Open Legal Data Case Annotations API
  slug: openlegaldata-io-case-annotations-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Case Markers API from Open Legal Data, for case markers.
  name: Open Legal Data Case Markers API
  slug: openlegaldata-io-case-markers-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Cases API from Open Legal Data, for cases.
  name: Open Legal Data Cases API
  slug: openlegaldata-io-cases-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Citations API from Open Legal Data, for citations.
  name: Open Legal Data Citations API
  slug: openlegaldata-io-citations-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Cities API from Open Legal Data, for cities.
  name: Open Legal Data Cities API
  slug: openlegaldata-io-cities-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Countries API from Open Legal Data, for countries.
  name: Open Legal Data Countries API
  slug: openlegaldata-io-countries-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Courts API from Open Legal Data, for courts.
  name: Open Legal Data Courts API
  slug: openlegaldata-io-courts-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Law Books API from Open Legal Data, for law books.
  name: Open Legal Data Law Books API
  slug: openlegaldata-io-law-books-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Laws API from Open Legal Data, for laws.
  name: Open Legal Data Laws API
  slug: openlegaldata-io-laws-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The mcp API from Open Legal Data, for mcp.
  name: Open Legal Data MCP API
  slug: openlegaldata-io-mcp-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Me API from Open Legal Data, for me.
  name: Open Legal Data Me API
  slug: openlegaldata-io-me-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The oauth API from Open Legal Data, for oauth.
  name: Open Legal Data OAuth API
  slug: openlegaldata-io-oauth-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The References API from Open Legal Data, for references.
  name: Open Legal Data References API
  slug: openlegaldata-io-references-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The States API from Open Legal Data, for states.
  name: Open Legal Data States API
  slug: openlegaldata-io-states-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Token Auth API from Open Legal Data, for token auth.
  name: Open Legal Data Token Auth API
  slug: openlegaldata-io-token-auth-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Users API from Open Legal Data, for users.
  name: Open Legal Data Users API
  slug: openlegaldata-io-users-api
- baseURL: https://de.openlegaldata.io/
  baseurl_source: declared
  description: The Whoami API from Open Legal Data, for whoami.
  name: Open Legal Data Whoami API
  slug: openlegaldata-io-whoami-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/openlegaldata-io/agentic-access/openlegaldata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openlegaldata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/openlegaldata-io/rate-limits/openlegaldata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openlegaldata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openlegaldata-io/plans/openlegaldata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openlegaldata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openlegaldata-io/rules/openlegaldata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/openlegaldata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/openlegaldata-io/vocabulary/openlegaldata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openlegaldata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openlegaldata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openlegaldata-io/data-model/openlegaldata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openlegaldata-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/openlegaldata-io/conventions/openlegaldata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openlegaldata-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/openlegaldata-io/scopes/openlegaldata-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openlegaldata-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/openlegaldata-io/lifecycle/openlegaldata-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/openlegaldata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openlegaldata-io/lifecycle/openlegaldata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openlegaldata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openlegaldata-io/errors/openlegaldata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openlegaldata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openlegaldata-io/conformance/openlegaldata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openlegaldata-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/openlegaldata-io/mcp/openlegaldata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/openlegaldata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/openlegaldata-io/mcp/openlegaldata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openlegaldata-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openlegaldata-io/well-known/openlegaldata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openlegaldata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/openlegaldata-io/hosts/openlegaldata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openlegaldata-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/openlegaldata-io/integrations/openlegaldata-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openlegaldata-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openlegaldata-io/vendors/openlegaldata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openlegaldata-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/openlegaldata-io/packages/openlegaldata-io-packages.yml
  title: ''
  type: SDKs
  url: packages/openlegaldata-io-packages.yml
- group: build
  href: https://artifacts.apis.io/openlegaldata-io/packages/openlegaldata-io-packages.yml
  title: ''
  type: Packages
  url: packages/openlegaldata-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://openlegaldata.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://de.openlegaldata.io/pages/api/
- group: docs
  title: ''
  type: Documentation
  url: https://openlegaldata.github.io/oldp/main/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://de.openlegaldata.io/api/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://openlegaldata.github.io/oldp/main/getting-started.html
- group: company
  title: ''
  type: Blog
  url: https://openlegaldata.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openlegaldata
- group: start
  title: ''
  type: SignUp
  url: https://de.openlegaldata.io/accounts/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://de.openlegaldata.io/pages/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://de.openlegaldata.io/pages/privacy/
- group: operate
  title: ''
  type: Support
  url: https://de.openlegaldata.io/contact/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/WCy3aq25ZF
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/open-legal-data/
- group: company
  title: ''
  type: About
  url: https://openlegaldata.io/about
- group: auth
  href: https://artifacts.apis.io/openlegaldata-io/authentication/openlegaldata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openlegaldata-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openlegaldata-io/security/openlegaldata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openlegaldata-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://de.openlegaldata.io/pages/privacy/
- group: other
  title: ''
  type: NoticeAndAction
  url: https://de.openlegaldata.io/contact/report_content
created: '2026-12-25'
description: Open Legal Data is an open-source, non-profit legal data platform (OLDP) that publishes German court decisions (Rechtsprechung) and federal laws (Gesetze) as open data under the Open Database License. Its German instance at de.openlegaldata.io offers a REST API (Swagger 2.0 schema) for cases, laws, law books, courts, full-text search, citation validation and the case-law citation graph, a remote MCP server for AI assistants such as Claude and ChatGPT, and complete dataset snapshots on Hugging Face. Anonymous access is rate limited; a free account with an API token raises the budget.
image: https://de.openlegaldata.io/static/images/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at de.openlegaldata.io; 19 tools listed.
  name: Open Legal Data MCP Server
  slug: open-legal-data-mcp-server
modified: '2026-12-25'
name: Open Legal Data
nav: Providers
network: true
overview: 'Open Legal Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Annotation Labels API, Case Annotations API, Case Markers API, and 16 more. Tagged areas include Company, Legal, Open Data, Court Decisions, and Legislation.


  The Open Legal Data catalog on APIs.io includes 1 Spectral governance ruleset.


  Open Legal Data''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, support, authentication, and 32 more developer resources.'
plans:
- name: Open Legal Data Plans Pricing
  plan_count: 2
  slug: openlegaldata-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: Open Legal Data Rate Limits
  slug: openlegaldata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Open Legal Data API Rules
  rule_count: 37
  severity_counts:
    error: 27
    hint: 0
    info: 5
    warn: 5
  slug: openlegaldata-io-rules
scopes:
- name: Open Legal Data Scopes
  scope_count: 1
  slug: openlegaldata-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.31
      facet: regulatory
      mean: 13.3
      score: 35.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.72
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 59.6
    developer_ergonomics: 64.5
    discoverability: 68.3
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Open Legal Data Authentication
  slug: openlegaldata-io-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Open Legal Data Domain Security
  slug: openlegaldata-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: follow-citation-graph
  slug: openlegaldata-io-follow-citation-graph
  url: https://artifacts.apis.io/openlegaldata-io/skills/openlegaldata-io-follow-citation-graph.md
- name: search-german-case-law
  slug: openlegaldata-io-search-case-law
  url: https://artifacts.apis.io/openlegaldata-io/skills/openlegaldata-io-search-case-law.md
- name: validate-legal-citation
  slug: openlegaldata-io-validate-citation
  url: https://artifacts.apis.io/openlegaldata-io/skills/openlegaldata-io-validate-citation.md
slug: openlegaldata-io
tags:
- Company
- Legal
- Open Data
- Court Decisions
- Legislation
- Germany
- Case Law
- MCP
- Citations
website: https://openlegaldata.io/
---
