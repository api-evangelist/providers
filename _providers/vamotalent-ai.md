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
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Vamo Agentic Access
  operation_count: 40
  slug: vamotalent-ai-agentic-access
  summary_line: 40 operations · 17 acting
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server (registry name com.vamotalent/search) that adds read-only developer search, similar, enrich, deep_research and get_started tools to Claude, ChatGPT, Cursor, Codex, Ge
  name: Vamo Developer Search MCP Server
  slug: vamo-search-mcp
- baseURL: https://api.vamotalent.ai
  baseurl_source: declared
  description: 'Contact records for developers you are reaching out to. A contact carries no labels or tags: group contacts with projects and shortlists, which are the grouping primitives.'
  name: Vamo Contacts API
  slug: vamotalent-ai-contacts-api
- baseURL: https://api.vamotalent.ai
  baseurl_source: declared
  description: 'Full-depth GitHub research on a named developer or repository, persisted as a report the whole account can read, as JSON or as a PDF (the file itself, or a 15-minute download link). Three calls: start'
  name: Vamo Deep Research API
  slug: vamotalent-ai-deep-research-api
- baseURL: https://api.vamotalent.ai
  baseurl_source: declared
  description: Resolve identifiers (handles, GitHub or LinkedIn URLs, names, repos) to developer profiles, and enrich those profiles with facets. Enrichment is available inline for values Vamo already holds and as a
  name: Vamo Developers API
  slug: vamotalent-ai-developers-api
- baseURL: https://api.vamotalent.ai
  baseurl_source: declared
  description: Curated lists of developers Vamo publishes, each with the search requests that find them. No credential required.
  name: Vamo Discover API
  slug: vamotalent-ai-discover-api
- baseURL: https://api.vamotalent.ai
  baseurl_source: declared
  description: 'Public pricing: the sellable plans, the dollars-per-credit rate, and the per-facet price table. No credential required.'
  name: Vamo Pricing API
  slug: vamotalent-ai-pricing-api
- baseURL: https://api.vamotalent.ai
  baseurl_source: declared
  description: 'Find developers by what they have built: filters for the facts, a ranking for the meaning, in one request. Validate a query for free, then run it.'
  name: Vamo Search API
  slug: vamotalent-ai-search-api
- baseURL: https://api.vamotalent.ai
  baseurl_source: declared
  description: Ordered lists of developers you are considering. Add, move, copy, and remove members, pin the repository that makes the case for each one, keep notes about the list, and see which lists a developer is
  name: Vamo Shortlists API
  slug: vamotalent-ai-shortlists-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/vamotalent-ai/agentic-access/vamotalent-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vamotalent-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vamotalent-ai/rate-limits/vamotalent-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vamotalent-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vamotalent-ai/plans/vamotalent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vamotalent-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vamotalent-ai/rules/vamotalent-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vamotalent-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vamotalent-ai/json-ld/vamotalent-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vamotalent-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vamotalent-ai/vocabulary/vamotalent-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vamotalent-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vamotalent-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vamotalent-ai/data-model/vamotalent-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vamotalent-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vamotalent-ai/changelog/vamotalent-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vamotalent-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/vamotalent-ai/conventions/vamotalent-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vamotalent-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/vamotalent-ai/conventions/vamotalent-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vamotalent-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vamotalent-ai/scopes/vamotalent-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vamotalent-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://api.vamotalent.ai/openapi.json
- group: design
  href: https://artifacts.apis.io/vamotalent-ai/lifecycle/vamotalent-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vamotalent-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vamotalent-ai/errors/vamotalent-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vamotalent-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/vamotalent-ai/errors/vamotalent-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vamotalent-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vamotalent-ai/conformance/vamotalent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vamotalent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vamotalent-ai/llms/vamotalent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vamotalent-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/vamotalent-ai/mcp/vamotalent-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vamotalent-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vamotalent-ai/mcp/vamotalent-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vamotalent-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vamotalent-ai/well-known/vamotalent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vamotalent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vamotalent-ai/hosts/vamotalent-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vamotalent-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/vamotalent-ai/integrations/vamotalent-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vamotalent-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vamotalent-ai/vendors/vamotalent-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vamotalent-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/vamotalent-ai/packages/vamotalent-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/vamotalent-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/vamotalent-ai/packages/vamotalent-ai-packages.yml
  title: ''
  type: Packages
  url: packages/vamotalent-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/vamotalent-ai/authentication/vamotalent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vamotalent-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vamotalent-ai/security/vamotalent-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vamotalent-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vamotalent-ai/security/vamotalent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vamotalent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vamotalent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vamotalent.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://vamotalent.com/docs/reference/getv2contacts
- group: start
  title: ''
  type: GettingStarted
  url: https://vamotalent.com/docs/guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://vamotalent.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vamo-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://vamotalent.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vamotalent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vamotalent.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://vamotalent.com/docs/changelog
- group: start
  title: ''
  type: SignUp
  url: https://app.vamotalent.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vamotalent.com/agents
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vamotalent.com/privacy
- group: learn
  title: ''
  type: DecisionRecourse
  url: https://vamotalent.com/privacy
created: '2026-12-24'
description: Vamo (vamotalent.com; vamotalent.ai redirects there and hosts the API and app) is a hiring network for software engineers that knows people by what they have built on GitHub rather than by their resume. Companies use the Vamo developer-search REST API at api.vamotalent.ai and a remote OAuth MCP server to search engineers by code, repositories and contributions, find similar developers, enrich GitHub or LinkedIn identities, run deep-research reports, and manage contacts and shortlists. Engineers use Vamo Jobs, which matches open engineering roles to their GitHub work and is also published as an MCP server listed in the MCP Registry as com.vamotalent/jobs.
image: https://vamotalent.com/og/home.png
json_schemas:
- name: ContactBundle
  property_count: 5
  slug: vamotalent-ai-contact-bundle
- name: DeepResearchRepoReport
  property_count: 29
  slug: vamotalent-ai-deep-research-repo-report
- name: DeepResearchReport
  property_count: 26
  slug: vamotalent-ai-deep-research-report
- name: DeveloperBulkLookupResponse
  property_count: 2
  slug: vamotalent-ai-developer-bulk-lookup-response
- name: PublicDiscoverLists
  property_count: 1
  slug: vamotalent-ai-public-discover-lists
- name: SimilarDeveloperQuery
  property_count: 17
  slug: vamotalent-ai-similar-developer-query
jsonld:
- class_count: 69
  name: Vamotalent Ai Context
  property_count: 270
  slug: vamotalent-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.vamotalent.ai requiring OAuth; 5 tools listed.
  name: Vamo developer search MCP server
  slug: vamo-developer-search-mcp-server
modified: '2026-12-24'
name: Vamo
nav: Providers
network: true
overview: 'Vamo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Contacts API, Deep Research API, Developers API, and 5 more. Tagged areas include Company, Recruiting, Developer Search, GitHub, and Talent Sourcing.


  The Vamo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vamo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Vamo Plans Pricing
  plan_count: 2
  slug: vamotalent-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 40
  name: Vamo Rate Limits
  slug: vamotalent-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Vamo API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 8
  slug: vamotalent-ai-rules
scopes:
- name: Vamo Scopes
  scope_count: 10
  slug: vamotalent-ai-scopes
  summary_line: 10 scopes
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.85
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 79.2
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vamo Authentication
  slug: vamotalent-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Vamo Domain Security
  slug: vamotalent-ai-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: Vamo Trust Center
  slug: vamotalent-ai-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: enrich-developers
  slug: vamotalent-ai-enrich-developers
  url: https://artifacts.apis.io/vamotalent-ai/skills/vamotalent-ai-enrich-developers.md
- name: manage-shortlists
  slug: vamotalent-ai-manage-shortlists
  url: https://artifacts.apis.io/vamotalent-ai/skills/vamotalent-ai-manage-shortlists.md
- name: run-deep-research
  slug: vamotalent-ai-run-deep-research
  url: https://artifacts.apis.io/vamotalent-ai/skills/vamotalent-ai-run-deep-research.md
- name: search-developers
  slug: vamotalent-ai-search-developers
  url: https://artifacts.apis.io/vamotalent-ai/skills/vamotalent-ai-search-developers.md
slug: vamotalent-ai
tags:
- Company
- Recruiting
- Developer Search
- GitHub
- Talent Sourcing
- Hiring
- MCP
- Artificial Intelligence
- Job
website: https://vamotalent.com/
---
