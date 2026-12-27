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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Arihaan Agentic Access
  operation_count: 27
  slug: arihaan-ai-agentic-access
  summary_line: 27 operations · 3 acting
api_count: 2
apis:
- description: A remote, read-only Model Context Protocol server over Streamable HTTP serving the same jobs, companies and people data as the REST APIs, authenticated by OAuth 2.1 sign-in for AI apps or a Bearer API
  name: Arihaan MCP Server
  slug: arihaan-mcp-server
- baseURL: https://jobs-api.arihaan.ai
  baseurl_source: declared
  description: The Balance API from Arihaan, for balance.
  name: Arihaan Balance API
  slug: arihaan-ai-balance-api
- baseURL: https://jobs-api.arihaan.ai
  baseurl_source: declared
  description: The Companies API from Arihaan, for companies.
  name: Arihaan Companies API
  slug: arihaan-ai-companies-api
- baseURL: https://jobs-api.arihaan.ai
  baseurl_source: declared
  description: The Export API from Arihaan, for export.
  name: Arihaan Export API
  slug: arihaan-ai-export-api
- baseURL: https://jobs-api.arihaan.ai
  baseurl_source: declared
  description: The Feed API from Arihaan, for feed.
  name: Arihaan Feed API
  slug: arihaan-ai-feed-api
- baseURL: https://jobs-api.arihaan.ai
  baseurl_source: declared
  description: The Jobs API from Arihaan, for jobs.
  name: Arihaan Jobs API
  slug: arihaan-ai-jobs-api
- baseURL: https://jobs-api.arihaan.ai
  baseurl_source: declared
  description: The Meta API from Arihaan, for meta.
  name: Arihaan Meta API
  slug: arihaan-ai-meta-api
- baseURL: https://people-api.arihaan.ai
  baseurl_source: declared
  description: The People API from Arihaan, for people.
  name: Arihaan People API
  slug: arihaan-ai-people-api
- baseURL: https://people-api.arihaan.ai
  baseurl_source: declared
  description: The Profile API from Arihaan, for profile.
  name: Arihaan Profile API
  slug: arihaan-ai-profile-api
- baseURL: https://jobs-api.arihaan.ai
  baseurl_source: declared
  description: The Rates API from Arihaan, for rates.
  name: Arihaan Rates API
  slug: arihaan-ai-rates-api
- baseURL: https://jobs-api.arihaan.ai
  baseurl_source: declared
  description: The Usage API from Arihaan, for usage.
  name: Arihaan Usage API
  slug: arihaan-ai-usage-api
artifact_total: 29
common:
- group: company
  title: ''
  type: Newsroom
  url: https://arihaan.ai/media/arihaan-jobs.mp4
- group: agent
  href: https://artifacts.apis.io/arihaan-ai/agentic-access/arihaan-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arihaan-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/arihaan-ai/rate-limits/arihaan-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arihaan-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arihaan-ai/plans/arihaan-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arihaan-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arihaan-ai/rules/arihaan-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/arihaan-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/arihaan-ai/json-ld/arihaan-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arihaan-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/arihaan-ai/vocabulary/arihaan-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arihaan-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arihaan-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arihaan-ai/data-model/arihaan-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arihaan-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/arihaan-ai/changelog/arihaan-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arihaan-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/arihaan-ai/conventions/arihaan-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arihaan-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arihaan-ai/scopes/arihaan-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/arihaan-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/arihaan-ai/lifecycle/arihaan-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arihaan-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arihaan-ai/errors/arihaan-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arihaan-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arihaan-ai/conformance/arihaan-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arihaan-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arihaan-ai/llms/arihaan-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arihaan-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/arihaan-ai/mcp/arihaan-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/arihaan-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arihaan-ai/mcp/arihaan-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arihaan-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/arihaan-ai/well-known/arihaan-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arihaan-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/arihaan-ai/hosts/arihaan-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arihaan-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/arihaan-ai/integrations/arihaan-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/arihaan-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arihaan-ai/vendors/arihaan-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arihaan-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arihaan-ai/authentication/arihaan-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arihaan-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arihaan-ai/security/arihaan-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arihaan-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arihaan.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://jobs.arihaan.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://jobs.arihaan.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://jobs.arihaan.ai/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://jobs.arihaan.ai/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://jobs.arihaan.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://jobs.arihaan.ai/login
- group: start
  title: ''
  type: Login
  url: https://jobs.arihaan.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobs.arihaan.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobs.arihaan.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://jobs.arihaan.ai/contact
- group: build
  title: ''
  type: Integrations
  url: https://jobs.arihaan.ai/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://people.arihaan.ai/privacy
created: '2026-12-24'
description: 'Arihaan (Arihaan Data Services LLC) sells two datasets through one remote MCP connector for ChatGPT, Claude and any MCP client, and through REST APIs: live job postings read daily from employers'' own career sites (Workday, Greenhouse, Lever and other hiring platforms), with company profiles, pay and skills summaries, a nightly new-jobs and closed-ids feed and CSV/NDJSON export; and B2B people data with LinkedIn URL, work email and phone. Access is by API key or OAuth 2.1 sign-in, paid from a prepaid balance or a monthly plan.'
image: https://arihaan.ai/media/arihaan-jobs-share.jpg
json_schemas:
- name: ClosedPage
  property_count: 2
  slug: arihaan-ai-closed-page
- name: Count
  property_count: 1
  slug: arihaan-ai-count
- name: JobPage
  property_count: 3
  slug: arihaan-ai-job-page
- name: Job
  property_count: 26
  slug: arihaan-ai-job
- name: Salary
  property_count: 2
  slug: arihaan-ai-salary
jsonld:
- class_count: 6
  name: Arihaan Ai Context
  property_count: 33
  slug: arihaan-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at jobs-api.arihaan.ai over streamable HTTP requiring OAuth; 13 tools listed.
  name: Arihaan MCP server
  slug: arihaan-mcp-server
modified: '2026-12-24'
name: Arihaan
nav: Providers
network: true
overview: 'Arihaan publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Balance API, Companies API, Export API, and 8 more. Tagged areas include Company, Job, Job Postings, Labor Market Data, and Company Data.


  The Arihaan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arihaan''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Arihaan Plans Pricing
  plan_count: 6
  slug: arihaan-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 42
  name: Arihaan Rate Limits
  slug: arihaan-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Arihaan API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 6
  slug: arihaan-ai-rules
scopes:
- name: Arihaan Scopes
  scope_count: 1
  slug: arihaan-ai-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 59.1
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
    base: 57.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.06
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 72.3
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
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
  name: Arihaan Authentication
  slug: arihaan-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Arihaan Domain Security
  slug: arihaan-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: arihaan-ai-find-people
  slug: arihaan-ai-find-people
  url: https://artifacts.apis.io/arihaan-ai/skills/arihaan-ai-find-people.md
- name: arihaan-ai-research-company-hiring
  slug: arihaan-ai-research-company-hiring
  url: https://artifacts.apis.io/arihaan-ai/skills/arihaan-ai-research-company-hiring.md
- name: arihaan-ai-search-jobs
  slug: arihaan-ai-search-jobs
  url: https://artifacts.apis.io/arihaan-ai/skills/arihaan-ai-search-jobs.md
- name: arihaan-ai-sync-job-feed
  slug: arihaan-ai-sync-job-feed
  url: https://artifacts.apis.io/arihaan-ai/skills/arihaan-ai-sync-job-feed.md
slug: arihaan-ai
tags:
- Company
- Job
- Job Postings
- Labor Market Data
- Company Data
- People Data
- B2B Data
- MCP
- Recruiting
website: https://arihaan.ai/
---
