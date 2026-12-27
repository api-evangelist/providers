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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 42.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.prospeo.io
  baseurl_source: declared
  description: Enrich a person (verified email, optional mobile) or a company, enrich people and companies in bulk, search people and companies with filters, retrieve valid filter values, and read account credit usa
  name: Prospeo REST API
  slug: prospeo-rest-api
- description: Model Context Protocol server exposing Prospeo search and enrichment as agent tools. Hosted at https://mcp.prospeo.io (OAuth 2.0 or X-KEY API key) and available as a local stdio server via npx -y @pro
  name: Prospeo MCP Server
  slug: prospeo-mcp-server
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/prospeo-io/rate-limits/prospeo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prospeo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prospeo-io/plans/prospeo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prospeo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prospeo-io/rules/prospeo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/prospeo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/prospeo-io/json-ld/prospeo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prospeo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/prospeo-io/vocabulary/prospeo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prospeo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prospeo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prospeo-io/data-model/prospeo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prospeo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/prospeo-io/conventions/prospeo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prospeo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/prospeo-io/security/prospeo-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prospeo-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prospeo-io/authentication/prospeo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prospeo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prospeo-io/scopes/prospeo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/prospeo-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/prospeo-io/lifecycle/prospeo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prospeo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prospeo-io/errors/prospeo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prospeo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prospeo-io/conformance/prospeo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prospeo-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/prospeo-io/mcp/prospeo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/prospeo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/prospeo-io/mcp/prospeo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prospeo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prospeo-io/well-known/prospeo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prospeo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/prospeo-io/hosts/prospeo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prospeo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/prospeo-io/integrations/prospeo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/prospeo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prospeo-io/vendors/prospeo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prospeo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/prospeo-io/packages/prospeo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/prospeo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/prospeo-io/packages/prospeo-io-packages.yml
  title: ''
  type: Packages
  url: packages/prospeo-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prospeo.io/
- group: auth
  href: https://artifacts.apis.io/prospeo-io/security/prospeo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prospeo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prospeo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://prospeo.io/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://prospeo.io/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://prospeo.io/api-docs/authentication
- group: operate
  title: ''
  type: Support
  url: https://help.prospeo.io/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://prospeo.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.prospeo.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prospeo.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prospeo.io/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://prospeo.io/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://prospeo.io/optout
- group: operate
  title: ''
  type: IncidentNotification
  url: https://prospeo.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://prospeo.io/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://prospeo.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prospeo-v2
- group: company
  title: ''
  type: Twitter
  url: https://x.com/prospeo_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@prospeo
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://help.prospeo.io/mcp
  - status: 200
    url: https://prospeo.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Prospeo is a B2B contact and company data platform that finds verified professional emails and mobile numbers and enriches people and companies with firmographic, funding and technology data. Its developer surface is a REST API at api.prospeo.io (person and company enrichment, bulk enrichment, people and company search with filters, filter value suggestions and account usage), authenticated with an X-KEY header and metered in credits, plus a hosted MCP server at mcp.prospeo.io (OAuth 2.0 or API key) and a local stdio MCP package on npm for AI agents.
json_schemas:
- name: GetAccountInformationResponse
  property_count: 8
  slug: prospeo-io-get-account-information-response
- name: PostBulkEnrichPersonRequest
  property_count: 11
  slug: prospeo-io-post-bulk-enrich-person-request
- name: PostBulkEnrichPersonResponse
  property_count: 8
  slug: prospeo-io-post-bulk-enrich-person-response
- name: PostSearchCompanyResponse
  property_count: 4
  slug: prospeo-io-post-search-company-response
- name: PostSearchSuggestionsRequest
  property_count: 22
  slug: prospeo-io-post-search-suggestions-request
- name: PostSearchSuggestionsResponse
  property_count: 7
  slug: prospeo-io-post-search-suggestions-response
jsonld:
- class_count: 15
  name: Prospeo Io Context
  property_count: 66
  slug: prospeo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.prospeo.io requiring OAuth; 8 tools listed.
  name: Prospeo MCP Server
  slug: prospeo-mcp-server
modified: '2026-12-25'
name: Prospeo
nav: Providers
network: true
overview: 'Prospeo is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, B2B Data, Data Enrichment, Email Finder, and Lead Generation.


  The Prospeo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prospeo''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, YouTube channel, and 34 more developer resources.'
plans:
- name: Prospeo Plans Pricing
  plan_count: 4
  slug: prospeo-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 18
  name: Prospeo Rate Limits
  slug: prospeo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Prospeo API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: prospeo-io-rules
scopes:
- name: Prospeo Scopes
  scope_count: 1
  slug: prospeo-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.34
      facet: regulatory
      mean: 15.1
      score: 50.7
      weight: 0.15
    base: 48.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.72
  coverage:
    artifact_dirs: 24
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 52.9
    discoverability: 65.0
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Prospeo Authentication
  slug: prospeo-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Prospeo Domain Security
  slug: prospeo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Prospeo Trust Center
  slug: prospeo-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: prospeo-build-prospect-list
  slug: prospeo-io-build-prospect-list
  url: https://artifacts.apis.io/prospeo-io/skills/prospeo-io-build-prospect-list.md
- name: prospeo-enrich-accounts
  slug: prospeo-io-enrich-accounts
  url: https://artifacts.apis.io/prospeo-io/skills/prospeo-io-enrich-accounts.md
- name: prospeo-find-contact
  slug: prospeo-io-find-contact
  url: https://artifacts.apis.io/prospeo-io/skills/prospeo-io-find-contact.md
slug: prospeo-io
tags:
- Company
- B2B Data
- Data Enrichment
- Email Finder
- Lead Generation
- Sales Intelligence
- MCP
website: https://prospeo.io/
---
