---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 3
  name: Elicit Agentic Access
  operation_count: 62
  slug: elicit-agentic-access
  summary_line: 62 operations · 31 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://elicit.com/api/v2
  baseurl_source: declared
  description: 'Your library: saved papers (sources) and the collections that group them, including items shared with you. ### Conventions - A detail endpoint returns the resource. A list endpoint returns `{ <items>,'
  name: Elicit Library API
  slug: elicit-library-api
- baseURL: https://elicit.com/api/v2
  baseurl_source: declared
  description: 'Projects: the shared workspaces that group sessions, files, and artifacts, including those shared with you. ### Conventions - A detail endpoint returns the resource. The list endpoint returns `{ proje'
  name: Elicit Projects API
  slug: elicit-projects-api
- baseURL: https://elicit.com/api/v2
  baseurl_source: declared
  description: Create reports and fetch their status and results.
  name: Elicit Reports API
  slug: elicit-reports-api
- baseURL: https://elicit.com/api/v2
  baseurl_source: declared
  description: Stateful research sessions with incremental activity, follow-up messages, file uploads, and downloadable artifacts. Owners, share recipients (direct or through a project), and any signed-in user for a
  name: Elicit Research Agent API
  slug: elicit-research-agent-api
- baseURL: https://elicit.com/api/v2
  baseurl_source: declared
  description: 'Schedule a recurring instruction against an existing Research Agent session, manage its lifecycle, inspect its run history, or request an immediate run. ### Conventions - Routines are available to eli'
  name: Elicit Routines API
  slug: elicit-routines-api
- baseURL: https://elicit.com/api/v2
  baseurl_source: declared
  description: One-shot searches over papers and clinical trials.
  name: Elicit Search API
  slug: elicit-search-api
- baseURL: https://elicit.com/api/v2
  baseurl_source: declared
  description: Long-running research sessions. Reports, systematic reviews, and Research Agent sessions are kinds of sessions; list and resume them uniformly here, or use the typed subsections to create them and fet
  name: Elicit Sessions API
  slug: elicit-sessions-api
- baseURL: https://elicit.com/api/v2
  baseurl_source: declared
  description: Create systematic reviews and fetch their status and results.
  name: Elicit Systematic Reviews API
  slug: elicit-systematic-reviews-api
- baseURL: https://elicit.com/api/v2
  baseurl_source: declared
  description: Report plan usage and extra usage — the account-settings usage meter, over the API.
  name: Elicit Usage API
  slug: elicit-usage-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/elicit/capabilities/elicit-capability-edges.yml
  title: Elicit Business Capability Map
  type: CapabilityMap
  url: capabilities/elicit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/elicit/agentic-access/elicit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elicit-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/elicit/rules/elicit-rules.yml
  title: ''
  type: Spectral
  url: rules/elicit-rules.yml
- group: design
  href: https://artifacts.apis.io/elicit/json-ld/elicit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elicit-context.jsonld
- group: design
  href: https://artifacts.apis.io/elicit/vocabulary/elicit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elicit-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/elicit/data-model/elicit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elicit-data-model.yml
- group: design
  href: https://artifacts.apis.io/elicit/errors/elicit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elicit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elicit/conformance/elicit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elicit-conformance.yml
- group: auth
  href: https://artifacts.apis.io/elicit/well-known/elicit-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elicit-support-security.txt
- group: agent
  href: https://artifacts.apis.io/elicit/well-known/elicit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elicit-well-known.yml
- group: other
  href: https://artifacts.apis.io/elicit/hosts/elicit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elicit-hosts.yml
- group: other
  href: https://artifacts.apis.io/elicit/vendors/elicit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elicit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elicit/security/elicit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elicit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/elicit/authentication/elicit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elicit-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://elicit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.elicit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.elicit.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://elicit.com/welcome
- group: operate
  title: ''
  type: Support
  url: https://support.elicit.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.elicit.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elicit
- group: commercial
  title: ''
  type: Pricing
  url: https://elicit.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elicit.com/operations/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elicit.com/operations/terms
created: '2026-11-29'
description: Elicit is an AI research assistant platform that helps users automate systematic literature reviews, generate research reports, and extract data from scientific papers. It offers customizable research agents, search across millions of papers, and tools for pharma, education, and medtech industries, aiming to save researchers time and improve decision‑making.
json_schemas:
- name: CreateAgentSessionResponse
  property_count: 6
  slug: elicit-create-agent-session-response
- name: GetAgentSessionArtifactContentResponse
  property_count: 0
  slug: elicit-get-agent-session-artifact-content-response
- name: GetLibrarySourceResponse
  property_count: 17
  slug: elicit-get-library-source-response
- name: ReportSessionDetail
  property_count: 15
  slug: elicit-report-session-detail
- name: RoutineRunList
  property_count: 2
  slug: elicit-routine-run-list
- name: SystematicReviewSessionDetail
  property_count: 11
  slug: elicit-systematic-review-session-detail
jsonld:
- class_count: 75
  name: Elicit Context
  property_count: 168
  slug: elicit-context
layout: provider
modified: '2026-11-29'
name: Elicit
nav: Providers
network: true
overview: 'Elicit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Library API, Projects API, Reports API, and 6 more. Tagged areas include Company, Artificial Intelligence, Research, Automation, and Literature Review.


  The Elicit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Elicit''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Elicit API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 7
  slug: elicit-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 47.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.11
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Elicit Authentication
  slug: elicit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Elicit Domain Security
  slug: elicit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elicit
tags:
- Company
- Artificial Intelligence
- Research
- Automation
- Literature Review
- Data Extraction
website: https://elicit.com/
---
