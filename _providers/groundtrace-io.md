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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 2
  name: Groundtrace Agentic Access
  operation_count: 44
  slug: groundtrace-io-agentic-access
  summary_line: 44 operations · 13 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: 'Remote MCP server (Streamable HTTP) that exposes Groundtrace to Claude, ChatGPT, Cursor and custom agents through five read-only tools: search_projects, enrich_projects, identify_org, get_evidence and'
  name: Groundtrace MCP Server
  slug: groundtrace-mcp-server
- baseURL: https://api.groundtrace.io
  baseurl_source: declared
  description: The companies API from Groundtrace, for companies.
  name: Groundtrace Companies API
  slug: groundtrace-io-companies-api
- baseURL: https://api.groundtrace.io
  baseurl_source: declared
  description: The coverage API from Groundtrace, for coverage.
  name: Groundtrace Coverage API
  slug: groundtrace-io-coverage-api
- baseURL: https://api.groundtrace.io
  baseurl_source: declared
  description: The evidence API from Groundtrace, for evidence.
  name: Groundtrace Evidence API
  slug: groundtrace-io-evidence-api
- baseURL: https://api.groundtrace.io
  baseurl_source: declared
  description: The keys API from Groundtrace, for keys.
  name: Groundtrace Keys API
  slug: groundtrace-io-keys-api
- baseURL: https://api.groundtrace.io
  baseurl_source: declared
  description: The ops API from Groundtrace, for ops.
  name: Groundtrace Ops API
  slug: groundtrace-io-ops-api
- baseURL: https://api.groundtrace.io
  baseurl_source: declared
  description: The projects API from Groundtrace, for projects.
  name: Groundtrace Projects API
  slug: groundtrace-io-projects-api
- baseURL: https://api.groundtrace.io
  baseurl_source: declared
  description: The public API from Groundtrace, for public.
  name: Groundtrace Public API
  slug: groundtrace-io-public-api
- baseURL: https://api.groundtrace.io
  baseurl_source: declared
  description: The usage API from Groundtrace, for usage.
  name: Groundtrace Usage API
  slug: groundtrace-io-usage-api
- baseURL: https://api.groundtrace.io
  baseurl_source: declared
  description: The watch API from Groundtrace, for watch.
  name: Groundtrace Watch API
  slug: groundtrace-io-watch-api
- baseURL: https://api.groundtrace.io
  baseurl_source: declared
  description: The website API from Groundtrace, for website.
  name: Groundtrace Website API
  slug: groundtrace-io-website-api
artifact_total: 30
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://groundtrace.io/developers
- group: agent
  href: https://artifacts.apis.io/groundtrace-io/agentic-access/groundtrace-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groundtrace-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/groundtrace-io/rate-limits/groundtrace-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groundtrace-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/groundtrace-io/plans/groundtrace-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groundtrace-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/groundtrace-io/rules/groundtrace-io-rules.yml
  title: ''
  type: Spectral
  url: rules/groundtrace-io-rules.yml
- group: design
  href: https://artifacts.apis.io/groundtrace-io/json-ld/groundtrace-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/groundtrace-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/groundtrace-io/vocabulary/groundtrace-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groundtrace-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/groundtrace-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/groundtrace-io/data-model/groundtrace-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groundtrace-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/groundtrace-io/conventions/groundtrace-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groundtrace-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/groundtrace-io/authentication/groundtrace-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groundtrace-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/groundtrace-io/lifecycle/groundtrace-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/groundtrace-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/groundtrace-io/errors/groundtrace-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groundtrace-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groundtrace-io/conformance/groundtrace-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groundtrace-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/groundtrace-io/overlays/groundtrace-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/groundtrace-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/groundtrace-io/llms/groundtrace-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groundtrace-io-llms.txt
- group: build
  href: https://artifacts.apis.io/groundtrace-io/mcp/groundtrace-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/groundtrace-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/groundtrace-io/well-known/groundtrace-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groundtrace-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/groundtrace-io/hosts/groundtrace-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/groundtrace-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/groundtrace-io/integrations/groundtrace-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/groundtrace-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/groundtrace-io/vendors/groundtrace-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/groundtrace-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/groundtrace-io/security/groundtrace-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groundtrace-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groundtrace.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.groundtrace.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://groundtrace.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://groundtrace.io/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://groundtrace.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.groundtrace.io
- group: start
  title: ''
  type: SignUp
  url: https://app.groundtrace.io/sign-up?redirect_url=https%3A%2F%2Fapp.groundtrace.io%2F
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groundtrace.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groundtrace.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://groundtrace.io/privacy
created: '2026-12-24'
description: Groundtrace is a US construction project database for subcontractors and suppliers. It tracks utility solar, battery storage, data centers, onshore and offshore wind, gas power plants, transmission lines, gas pipelines, fiber broadband and city building permits from public records such as grid interconnection queues, construction permits, county records and state filings, naming each project's stage, expected construction start, developer and builder, with a confirmed, reported or estimated status and the source behind every fact. The same data is served through a web app, a REST API and a remote MCP server for AI assistants.
image: https://groundtrace.io/og
json_schemas:
- name: Account
  property_count: 10
  slug: groundtrace-io-account
- name: ProjectMatchEntry
  property_count: 6
  slug: groundtrace-io-project-match-entry
- name: PublicNews
  property_count: 6
  slug: groundtrace-io-public-news
- name: PublicProject
  property_count: 23
  slug: groundtrace-io-public-project
- name: SearchRequest
  property_count: 10
  slug: groundtrace-io-search-request
- name: SiteManifest
  property_count: 16
  slug: groundtrace-io-site-manifest
jsonld:
- class_count: 120
  name: Groundtrace Io Context
  property_count: 340
  slug: groundtrace-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.groundtrace.io over streamable HTTP requiring OAuth; 5 tools listed.
  name: Groundtrace MCP Server
  slug: groundtrace
modified: '2026-12-24'
name: Groundtrace
nav: Providers
network: true
overview: 'Groundtrace publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Companies API, Coverage API, Evidence API, and 8 more. Tagged areas include Company, Construction, Construction Leads, Energy, and Data Center.


  The Groundtrace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Groundtrace''s developer surface includes authentication, API reference, documentation, getting-started guide, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Groundtrace Plans Pricing
  plan_count: 5
  slug: groundtrace-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Groundtrace Rate Limits
  slug: groundtrace-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Groundtrace API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 5
  slug: groundtrace-io-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 13.2
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.3
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Groundtrace Authentication
  slug: groundtrace-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Groundtrace Domain Security
  slug: groundtrace-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: groundtrace-io-find-construction-projects
  slug: groundtrace-io-find-construction-projects
  url: https://artifacts.apis.io/groundtrace-io/skills/groundtrace-io-find-construction-projects.md
- name: groundtrace-io-identify-builder
  slug: groundtrace-io-identify-builder
  url: https://artifacts.apis.io/groundtrace-io/skills/groundtrace-io-identify-builder.md
- name: groundtrace-io-manage-keys
  slug: groundtrace-io-manage-keys
  url: https://artifacts.apis.io/groundtrace-io/skills/groundtrace-io-manage-keys.md
- name: groundtrace-io-watch-projects
  slug: groundtrace-io-watch-projects
  url: https://artifacts.apis.io/groundtrace-io/skills/groundtrace-io-watch-projects.md
- name: groundtrace-io-watchlist-create-and-mark-seen
  slug: groundtrace-io-watchlist-create-and-mark-seen
  url: https://artifacts.apis.io/groundtrace-io/skills/groundtrace-io-watchlist-create-and-mark-seen.md
slug: groundtrace-io
tags:
- Company
- Construction
- Construction Leads
- Energy
- Data Center
- Infrastructure
- Public Records
- MCP
website: https://groundtrace.io/
---
