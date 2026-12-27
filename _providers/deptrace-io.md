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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Deptrace Agentic Access
  operation_count: 89
  slug: deptrace-io-agentic-access
  summary_line: 89 operations · 24 acting
api_count: 1
apis:
- description: Remote MCP server that lets AI assistants (Claude, ChatGPT, Grok Build and others) query a Deptrace architecture map; documented at https://api.deptrace.io/mcp and authenticated with the same Deptrace
  name: Deptrace MCP Server
  slug: deptrace-mcp-server
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Analyses API from Deptrace, for analyses.
  name: Deptrace Analyses API
  slug: deptrace-io-analyses-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Audit API from Deptrace, for audit.
  name: Deptrace Audit API
  slug: deptrace-io-audit-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Comments API from Deptrace, for comments.
  name: Deptrace Comments API
  slug: deptrace-io-comments-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Decisions API from Deptrace, for decisions.
  name: Deptrace Decisions API
  slug: deptrace-io-decisions-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Drafts API from Deptrace, for drafts.
  name: Deptrace Drafts API
  slug: deptrace-io-drafts-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Flows API from Deptrace, for flows.
  name: Deptrace Flows API
  slug: deptrace-io-flows-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Guide API from Deptrace, for guide.
  name: Deptrace Guide API
  slug: deptrace-io-guide-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Health API from Deptrace, for health.
  name: Deptrace Health API
  slug: deptrace-io-health-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The History API from Deptrace, for history.
  name: Deptrace History API
  slug: deptrace-io-history-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Items and edit kinds API from Deptrace, for items and edit kinds.
  name: Deptrace Items and edit kinds API
  slug: deptrace-io-items-and-edit-kinds-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Lineages API from Deptrace, for lineages.
  name: Deptrace Lineages API
  slug: deptrace-io-lineages-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Modules API from Deptrace, for modules.
  name: Deptrace Modules API
  slug: deptrace-io-modules-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Notes API from Deptrace, for notes.
  name: Deptrace Notes API
  slug: deptrace-io-notes-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Packages API from Deptrace, for packages.
  name: Deptrace Packages API
  slug: deptrace-io-packages-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Query API from Deptrace, for query.
  name: Deptrace Query API
  slug: deptrace-io-query-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Reports API from Deptrace, for reports.
  name: Deptrace Reports API
  slug: deptrace-io-reports-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Search API from Deptrace, for search.
  name: Deptrace Search API
  slug: deptrace-io-search-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Snapshots API from Deptrace, for snapshots.
  name: Deptrace Snapshots API
  slug: deptrace-io-snapshots-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Teams and persons API from Deptrace, for teams and persons.
  name: Deptrace Teams and persons API
  slug: deptrace-io-teams-and-persons-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Views API from Deptrace, for views.
  name: Deptrace Views API
  slug: deptrace-io-views-api
- baseURL: https://api.deptrace.io/
  baseurl_source: declared
  description: The Workspaces API from Deptrace, for workspaces.
  name: Deptrace Workspaces API
  slug: deptrace-io-workspaces-api
artifact_total: 40
common:
- group: agent
  href: https://artifacts.apis.io/deptrace-io/agentic-access/deptrace-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deptrace-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/deptrace-io/rate-limits/deptrace-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deptrace-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deptrace-io/plans/deptrace-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deptrace-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/deptrace-io/rules/deptrace-io-rules.yml
  title: ''
  type: Spectral
  url: rules/deptrace-io-rules.yml
- group: design
  href: https://artifacts.apis.io/deptrace-io/json-ld/deptrace-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deptrace-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/deptrace-io/vocabulary/deptrace-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deptrace-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/deptrace-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deptrace-io/data-model/deptrace-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deptrace-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/deptrace-io/components/deptrace-io-components.yml
  title: ''
  type: Components
  url: components/deptrace-io-components.yml
- group: design
  href: https://artifacts.apis.io/deptrace-io/conventions/deptrace-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/deptrace-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/deptrace-io/conventions/deptrace-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deptrace-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/deptrace-io/lifecycle/deptrace-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deptrace-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deptrace-io/errors/deptrace-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deptrace-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deptrace-io/conformance/deptrace-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deptrace-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/deptrace-io/overlays/deptrace-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deptrace-io-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/deptrace-io/well-known/deptrace-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deptrace-io-security.txt
- group: agent
  href: https://artifacts.apis.io/deptrace-io/well-known/deptrace-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deptrace-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/deptrace-io/hosts/deptrace-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/deptrace-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/deptrace-io/integrations/deptrace-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/deptrace-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deptrace-io/vendors/deptrace-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/deptrace-io-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deptrace
- group: auth
  href: https://artifacts.apis.io/deptrace-io/authentication/deptrace-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deptrace-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/deptrace-io/security/deptrace-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deptrace-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deptrace-io/security/deptrace-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deptrace-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deptrace.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deptrace.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.deptrace.io/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://api.deptrace.io/v1/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://deptrace.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://deptrace.io/support
- group: auth
  title: ''
  type: Security
  url: https://deptrace.io/security
- group: operate
  title: ''
  type: Roadmap
  url: https://deptrace.canny.io/feedback
- group: start
  title: ''
  type: SignUp
  url: https://app.deptrace.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deptrace.io/legal/customer-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deptrace.io/legal/privacy-policy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://deptrace.io/legal/legal-notice
created: '2026-12-24'
description: Deptrace is a dependency-mapping SaaS that shows which services, teams, vendors, policies and data stores rely on a system before you change or retire it ("see the blast radius before you make the change"). Teams model their system as a map of modules and dependencies, plan changes in reviewable drafts, analyze impact, record decisions and collaborate with comments. It connects to existing tools through a REST API, personal API tokens and service accounts, catalog import, GitHub and Jira integrations, and an MCP server for AI assistants. Deptrace is operated from the EU, with customer data stored in the EU, by Citasso Mobility S.R.L. of Bucharest, Romania.
image: https://deptrace.io/apple-touch-icon.png
json_schemas:
- name: EdgeTemplate
  property_count: 19
  slug: deptrace-io-edge-template
- name: InternalBlastRadiusReportRequest
  property_count: 12
  slug: deptrace-io-internal-blast-radius-report-request
- name: Module
  property_count: 24
  slug: deptrace-io-module
- name: Note
  property_count: 18
  slug: deptrace-io-note
- name: ViewDrawn
  property_count: 17
  slug: deptrace-io-view-drawn
- name: Workspace
  property_count: 26
  slug: deptrace-io-workspace
jsonld:
- class_count: 120
  name: Deptrace Io Context
  property_count: 329
  slug: deptrace-io-context
layout: provider
modified: '2026-12-24'
name: Deptrace
nav: Providers
network: true
overview: 'Deptrace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Analyses API, Audit API, Comments API, and 19 more. Tagged areas include Company, Dependency Mapping, Impact Analysis, Service Catalog, and Architecture.


  The Deptrace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Deptrace''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, support, signup flow, and 29 more developer resources.'
plans:
- name: Deptrace Plans Pricing
  plan_count: 3
  slug: deptrace-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 9
  name: Deptrace Rate Limits
  slug: deptrace-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Deptrace API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 9
  slug: deptrace-io-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.29
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 71.7
    developer_ergonomics: 45.9
    discoverability: 68.3
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Deptrace Authentication
  slug: deptrace-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Deptrace Domain Security
  slug: deptrace-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deptrace Vulnerability Disclosure
  slug: deptrace-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: assess-blast-radius-before-a-change
  slug: deptrace-io-assess-blast-radius-before-a-change
  url: https://artifacts.apis.io/deptrace-io/skills/deptrace-io-assess-blast-radius-before-a-change.md
- name: propose-changes-in-a-draft
  slug: deptrace-io-propose-changes-in-a-draft
  url: https://artifacts.apis.io/deptrace-io/skills/deptrace-io-propose-changes-in-a-draft.md
- name: query-and-search-the-architecture
  slug: deptrace-io-query-and-search-the-architecture
  url: https://artifacts.apis.io/deptrace-io/skills/deptrace-io-query-and-search-the-architecture.md
- name: sync-a-service-catalog-into-the-graph
  slug: deptrace-io-sync-a-service-catalog-into-the-graph
  url: https://artifacts.apis.io/deptrace-io/skills/deptrace-io-sync-a-service-catalog-into-the-graph.md
slug: deptrace-io
tags:
- Company
- Dependency Mapping
- Impact Analysis
- Service Catalog
- Architecture
- Change Management
- MCP
- Software-as-a-Service
website: https://deptrace.io/
---
