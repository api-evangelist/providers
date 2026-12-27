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
  - rate-limits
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
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: JobPostings API Agentic Access
  operation_count: 14
  slug: jobpostingsapi-com-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- baseURL: https://api.jobpostingsapi.com
  baseurl_source: declared
  description: The Companies API from JobPostings API, for companies.
  name: JobPostings API Companies API
  slug: jobpostingsapi-com-companies-api
- baseURL: https://api.jobpostingsapi.com
  baseurl_source: declared
  description: The Feeds API from JobPostings API, for feeds.
  name: JobPostings API Feeds API
  slug: jobpostingsapi-com-feeds-api
- baseURL: https://api.jobpostingsapi.com
  baseurl_source: declared
  description: The Health API from JobPostings API, for health.
  name: JobPostings API Health API
  slug: jobpostingsapi-com-health-api
- baseURL: https://api.jobpostingsapi.com
  baseurl_source: declared
  description: The Jobs API from JobPostings API, for jobs.
  name: JobPostings API Jobs API
  slug: jobpostingsapi-com-jobs-api
- baseURL: https://api.jobpostingsapi.com
  baseurl_source: declared
  description: The Sources API from JobPostings API, for sources.
  name: JobPostings API Sources API
  slug: jobpostingsapi-com-sources-api
- baseURL: https://api.jobpostingsapi.com
  baseurl_source: declared
  description: The Taxonomy API from JobPostings API, for taxonomy.
  name: JobPostings API Taxonomy API
  slug: jobpostingsapi-com-taxonomy-api
- baseURL: https://api.jobpostingsapi.com
  baseurl_source: declared
  description: The Tools API from JobPostings API, for tools.
  name: JobPostings API Tools API
  slug: jobpostingsapi-com-tools-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/jobpostingsapi-com/agentic-access/jobpostingsapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jobpostingsapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jobpostingsapi-com/rate-limits/jobpostingsapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jobpostingsapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jobpostingsapi-com/plans/jobpostingsapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobpostingsapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jobpostingsapi-com/rules/jobpostingsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jobpostingsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jobpostingsapi-com/json-ld/jobpostingsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jobpostingsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jobpostingsapi-com/vocabulary/jobpostingsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobpostingsapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jobpostingsapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jobpostingsapi-com/data-model/jobpostingsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jobpostingsapi-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/jobpostingsapi-com/authentication/jobpostingsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobpostingsapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/jobpostingsapi-com/errors/jobpostingsapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobpostingsapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobpostingsapi-com/conformance/jobpostingsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobpostingsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jobpostingsapi-com/llms/jobpostingsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobpostingsapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jobpostingsapi-com/a2a/jobpostingsapi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jobpostingsapi-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/jobpostingsapi-com/mcp/jobpostingsapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobpostingsapi-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/jobpostingsapi-com/well-known/jobpostingsapi-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobpostingsapi-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/jobpostingsapi-com/well-known/jobpostingsapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobpostingsapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobpostingsapi-com/hosts/jobpostingsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobpostingsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobpostingsapi-com/vendors/jobpostingsapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobpostingsapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/jobpostingsapi-com/packages/jobpostingsapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/jobpostingsapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/jobpostingsapi-com/packages/jobpostingsapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/jobpostingsapi-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobpostingsapi.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://jobpostingsapi.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobpostingsapi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://jobpostingsapi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://jobpostingsapi.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jobpostingsapi
- group: auth
  href: https://artifacts.apis.io/jobpostingsapi-com/security/jobpostingsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobpostingsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobpostingsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://jobpostingsapi.com/docs
created: '2026-12-13'
description: JobPostings API provides real-time access to normalized job posting data from major ATS platforms such as Workday, Greenhouse, Lever, Ashby, SmartRecruiters, iCIMS, and Rippling. It aggregates and normalizes listings, offering delta feeds and a unified API for developers to query millions of active job postings across companies and career sites. The service includes a Multi-Channel Platform (MCP) for bulk data retrieval and credit‑based billing, enabling flexible integration into hiring analytics, job boards, and recruitment tools.
image: https://jobpostingsapi.com/opengraph-image?848b7593dee3a31f
json_schemas:
- name: JobFeedEvent
  property_count: 3
  slug: jobpostingsapi-com-job-feed-event
- name: JobRecord
  property_count: 34
  slug: jobpostingsapi-com-job-record
jsonld:
- class_count: 2
  name: Jobpostingsapi Com Context
  property_count: 37
  slug: jobpostingsapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at jobpostingsapi.com.
  name: JobPostings API MCP Server
  slug: jobpostingsapi-com-mcp-yml
modified: '2026-12-13'
name: JobPostings API
nav: Providers
network: true
overview: 'JobPostings API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Companies API, Feeds API, Health API, and 4 more. Tagged areas include Company, Job Postings, Applicant Tracking, Recruiting, and Data API.


  The JobPostings API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JobPostings API''s developer surface includes authentication, pricing, documentation, and 26 more developer resources.'
plans:
- name: JobPostings API Plans Pricing
  plan_count: 4
  slug: jobpostingsapi-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: JobPostings API Rate Limits
  slug: jobpostingsapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: JobPostings API API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: jobpostingsapi-com-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 55.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.53
  coverage:
    artifact_dirs: 23
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 34.2
    discoverability: 91.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: JobPostings API Authentication
  slug: jobpostingsapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: JobPostings API Domain Security
  slug: jobpostingsapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jobpostingsapi-com
tags:
- Company
- Job Postings
- Applicant Tracking
- Recruiting
- Data API
website: https://jobpostingsapi.com/
---
