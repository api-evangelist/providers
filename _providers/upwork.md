---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Upwork Agentic Access
  operation_count: 13
  slug: upwork-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 7
apis:
- baseURL: https://api.upwork.com/graphql
  baseurl_source: declared
  description: OAuth 2.0 token management for API access.
  name: Upwork Authentication API
  slug: upwork-authentication-api
- baseURL: https://api.upwork.com/graphql
  baseurl_source: declared
  description: Access and manage freelance contracts including terms, milestones, and time entries.
  name: Upwork Contracts API
  slug: upwork-contracts-api
- baseURL: https://api.upwork.com/graphql
  baseurl_source: declared
  description: Search and retrieve job postings on the Upwork marketplace.
  name: Upwork Jobs API
  slug: upwork-jobs-api
- baseURL: https://api.upwork.com/graphql
  baseurl_source: declared
  description: Read and send messages within active contracts.
  name: Upwork Messages API
  slug: upwork-messages-api
- baseURL: https://api.upwork.com/graphql
  baseurl_source: declared
  description: Team and organization management.
  name: Upwork Organizations API
  slug: upwork-organizations-api
- baseURL: https://api.upwork.com/graphql
  baseurl_source: declared
  description: Query freelancer and client user profiles, skills, and ratings.
  name: Upwork Profiles API
  slug: upwork-profiles-api
- baseURL: https://api.upwork.com/graphql
  baseurl_source: declared
  description: Financial and engagement reports for teams and organizations.
  name: Upwork Reports API
  slug: upwork-reports-api
artifact_total: 129
collections:
- collection_type: open
  name: Upwork GraphQL Authentication API
  slug: open-upwork-authentication-api
- collection_type: open
  name: Upwork GraphQL Authentication Contracts API
  slug: open-upwork-contracts-api
- collection_type: open
  name: Upwork GraphQL API
  slug: open-upwork-graphql-api
- collection_type: open
  name: Upwork GraphQL Authentication Jobs API
  slug: open-upwork-jobs-api
- collection_type: open
  name: Upwork GraphQL Authentication Messages API
  slug: open-upwork-messages-api
- collection_type: open
  name: Upwork GraphQL Authentication Organizations API
  slug: open-upwork-organizations-api
- collection_type: open
  name: Upwork GraphQL Authentication Profiles API
  slug: open-upwork-profiles-api
- collection_type: open
  name: Upwork GraphQL Authentication Reports API
  slug: open-upwork-reports-api
- collection_type: open
  name: Upwork REST API
  slug: open-upwork-rest-api
common:
- group: design
  href: https://artifacts.apis.io/upwork/rules/upwork-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/upwork-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/upwork/rules/upwork-rules.yml
  title: ''
  type: Spectral
  url: rules/upwork-rules.yml
- group: design
  href: https://artifacts.apis.io/upwork/rules/upwork-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/upwork-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/upwork/vocabulary/upwork-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/upwork-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/upwork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/upwork/data-model/upwork-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upwork-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://support.upwork.com/hc/en-us/articles/211067638
- group: design
  href: https://artifacts.apis.io/upwork/errors/upwork-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upwork-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upwork/conformance/upwork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upwork-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upwork/llms/upwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upwork-llms.txt
- group: agent
  href: https://artifacts.apis.io/upwork/mcp/upwork-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/upwork-mcp.yml
- group: agent
  href: https://artifacts.apis.io/upwork/well-known/upwork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upwork-well-known.yml
- group: other
  href: https://artifacts.apis.io/upwork/hosts/upwork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upwork-hosts.yml
- group: build
  href: https://artifacts.apis.io/upwork/integrations/upwork-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/upwork-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/upwork/vendors/upwork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upwork-vendors.yml
- group: auth
  href: https://artifacts.apis.io/upwork/security/upwork-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upwork-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/upwork/plans/upwork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upwork-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/upwork/rate-limits/upwork-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/upwork-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/upwork/finops/upwork-finops.yml
  title: ''
  type: FinOps
  url: finops/upwork-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.upwork.com/blog
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/upwork/python-upwork-oauth2/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/upwork/python-upwork-oauth2/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/upwork/python-upwork-oauth2/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/upwork/python-upwork-oauth2/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/upwork/agentic-access/upwork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upwork-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/upwork/security/upwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upwork-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/upwork/authentication/upwork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upwork-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upwork/scopes/upwork-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/upwork-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upwork
- group: company
  title: ''
  type: Website
  url: https://www.upwork.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.upwork.com/developer/documentation/graphql/api/docs/index.html
- group: start
  title: ''
  type: Portal
  url: https://www.upwork.com/developer
- group: operate
  title: ''
  type: Support
  url: https://support.upwork.com/hc/en-us/sections/17976982721555-Upwork-API
- group: auth
  title: ''
  type: Authentication
  url: https://support.upwork.com/hc/en-us/articles/115015933448-API-authentication-and-security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upwork
- group: build
  title: Python SDK (OAuth2)
  type: GitHubRepository
  url: https://github.com/upwork/python-upwork-oauth2
- group: build
  title: Node.js SDK (OAuth2)
  type: GitHubRepository
  url: https://github.com/upwork/node-upwork-oauth2
- group: build
  title: Java SDK (OAuth2)
  type: GitHubRepository
  url: https://github.com/upwork/java-upwork-oauth2
- group: build
  title: Go SDK (OAuth2)
  type: GitHubRepository
  url: https://github.com/upwork/golang-upwork-oauth2
- group: build
  title: Ruby SDK (OAuth2)
  type: GitHubRepository
  url: https://github.com/upwork/ruby-upwork-oauth2
- group: build
  title: PHP SDK (OAuth2)
  type: GitHubRepository
  url: https://github.com/upwork/php-upwork-oauth2
- group: build
  title: Perl SDK (OAuth2)
  type: GitHubRepository
  url: https://github.com/upwork/perl-upwork-oauth2
- group: design
  href: https://artifacts.apis.io/upwork/json-ld/upwork-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/upwork-context.jsonld
- group: design
  href: https://artifacts.apis.io/upwork/rules/upwork-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/upwork-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/upwork/vocabulary/upwork-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/upwork-vocabulary.yaml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upwork/upwork-agent-plugin
created: '2026-03-16'
description: Upwork is a global freelancing platform that connects businesses with independent professionals through a talent marketplace. The Upwork API enables developers to integrate Upwork features into their applications, including job search, contract management, messaging, profile access, and webhook event subscriptions. The API is primarily GraphQL-based at api.upwork.com/graphql, with OAuth 2.0 authentication. Key resources include job postings, contracts, user profiles, messages, and freelancer search. The platform serves over 800,000 clients and 18 million freelancers across 180+ countries.
examples:
- key_count: 2
  name: Graphql Budget Example
  slug: graphql-budget-example
- key_count: 4
  name: Graphql Client Example
  slug: graphql-client-example
- key_count: 10
  name: Graphql Contract Example
  slug: graphql-contract-example
- key_count: 2
  name: Graphql Contract List Response Example
  slug: graphql-contract-list-response-example
- key_count: 11
  name: Graphql Freelancer Profile Example
  slug: graphql-freelancer-profile-example
- key_count: 2
  name: Graphql Freelancer Search Response Example
  slug: graphql-freelancer-search-response-example
- key_count: 3
  name: Graphql Graph Ql Error Example
  slug: graphql-graph-ql-error-example
- key_count: 3
  name: Graphql Graph Ql Request Example
  slug: graphql-graph-ql-request-example
- key_count: 2
  name: Graphql Graph Ql Response Example
  slug: graphql-graph-ql-response-example
- key_count: 11
  name: Graphql Job Example
  slug: graphql-job-example
- key_count: 3
  name: Graphql Job Search Response Example
  slug: graphql-job-search-response-example
- key_count: 1
  name: Graphql Message Create Example
  slug: graphql-message-create-example
- key_count: 6
  name: Graphql Message Example
  slug: graphql-message-example
- key_count: 2
  name: Graphql Message List Response Example
  slug: graphql-message-list-response-example
- key_count: 4
  name: Graphql O Auth Token Example
  slug: graphql-o-auth-token-example
- key_count: 3
  name: Graphql Paging Example
  slug: graphql-paging-example
- key_count: 2
  name: Graphql Skill Example
  slug: graphql-skill-example
- key_count: 5
  name: Rest Engagement Example
  slug: rest-engagement-example
- key_count: 1
  name: Rest Engagement List Response Example
  slug: rest-engagement-list-response-example
- key_count: 1
  name: Rest Report Response Example
  slug: rest-report-response-example
- key_count: 4
  name: Rest Team Example
  slug: rest-team-example
- key_count: 1
  name: Rest Team List Response Example
  slug: rest-team-list-response-example
features:
- description: Search and filter job postings using marketplaceJobPostingsSearch GraphQL query with full-text and faceted search.
  name: Job Search
- description: Access active and completed contracts, contract terms, milestones, and time entries.
  name: Contract Management
- description: Read and send messages within active contracts using GraphQL mutations.
  name: Messaging
- description: Query freelancer and client profiles, skills, portfolios, and ratings.
  name: Profile Access
- description: Subscribe to events for real-time notifications when contracts, jobs, or messages change.
  name: Webhook Subscriptions
- description: Secure API access using OAuth 2.0 authorization code grant flow with refresh token support.
  name: OAuth 2.0 Authentication
- description: Official SDKs for Python, Node.js, Java, Go, Ruby, PHP, and Perl with OAuth2 support.
  name: Multi-Language SDKs
- description: Interactive GraphQL API explorer at upwork.com/developer/explorer for testing queries.
  name: GraphQL Explorer
finops:
- has_sources: false
  method: generated
  name: Upwork Finops
  primary_unit: request
  service_category: API
  slug: upwork-finops
  template: true
graphqls:
- description: The primary Upwork API surface, providing GraphQL queries and mutations for job search, profile access, contract management, and messaging. Authentication uses OAuth 2.0 authorization code flow. The A
  name: Upwork GraphQL API
  slug: upwork-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upwork.png
integrations:
- description: Official Power BI connector for importing Upwork data into business intelligence dashboards.
  name: PowerBI Connector
- description: Standard OAuth 2.0 integration with any identity provider supporting authorization code flow.
  name: OAuth 2.0 Providers
- description: Real-time event streaming to external systems via Upwork subscription webhooks.
  name: Webhook Integration
json_schemas:
- name: Budget
  property_count: 2
  slug: graphql-budget
- name: Client
  property_count: 4
  slug: graphql-client
- name: ContractListResponse
  property_count: 2
  slug: graphql-contract-list-response
- name: Contract
  property_count: 10
  slug: graphql-contract
- name: FreelancerProfile
  property_count: 11
  slug: graphql-freelancer-profile
- name: FreelancerSearchResponse
  property_count: 2
  slug: graphql-freelancer-search-response
- name: GraphQLError
  property_count: 3
  slug: graphql-graph-ql-error
- name: GraphQLRequest
  property_count: 3
  slug: graphql-graph-ql-request
- name: GraphQLResponse
  property_count: 2
  slug: graphql-graph-ql-response
- name: Job
  property_count: 11
  slug: graphql-job
- name: JobSearchResponse
  property_count: 3
  slug: graphql-job-search-response
- name: MessageCreate
  property_count: 1
  slug: graphql-message-create
- name: MessageListResponse
  property_count: 2
  slug: graphql-message-list-response
- name: Message
  property_count: 6
  slug: graphql-message
- name: OAuthToken
  property_count: 4
  slug: graphql-o-auth-token
- name: Paging
  property_count: 3
  slug: graphql-paging
- name: Skill
  property_count: 2
  slug: graphql-skill
- name: EngagementListResponse
  property_count: 1
  slug: rest-engagement-list-response
- name: Engagement
  property_count: 5
  slug: rest-engagement
- name: ReportResponse
  property_count: 1
  slug: rest-report-response
- name: TeamListResponse
  property_count: 1
  slug: rest-team-list-response
- name: Team
  property_count: 4
  slug: rest-team
- name: ContractListResponse
  property_count: 2
  slug: upwork-contract-list-response
- name: Contract
  property_count: 10
  slug: upwork-contract
- name: EngagementListResponse
  property_count: 1
  slug: upwork-engagement-list-response
- name: FreelancerProfile
  property_count: 11
  slug: upwork-freelancer-profile
- name: FreelancerSearchResponse
  property_count: 2
  slug: upwork-freelancer-search-response
- name: GraphQLRequest
  property_count: 3
  slug: upwork-graph-qlrequest
- name: GraphQLResponse
  property_count: 2
  slug: upwork-graph-qlresponse
- name: Job
  property_count: 11
  slug: upwork-job
- name: JobSearchResponse
  property_count: 3
  slug: upwork-job-search-response
- name: MessageCreate
  property_count: 1
  slug: upwork-message-create
- name: MessageListResponse
  property_count: 2
  slug: upwork-message-list-response
- name: Message
  property_count: 6
  slug: upwork-message
- name: OAuthToken
  property_count: 4
  slug: upwork-oauth-token
- name: ReportResponse
  property_count: 1
  slug: upwork-report-response
- name: TeamListResponse
  property_count: 1
  slug: upwork-team-list-response
json_structures:
- name: Graphql Budget Structure
  property_count: 2
  slug: graphql-budget-structure
- name: Graphql Client Structure
  property_count: 4
  slug: graphql-client-structure
- name: Graphql Contract List Response Structure
  property_count: 2
  slug: graphql-contract-list-response-structure
- name: Graphql Contract Structure
  property_count: 10
  slug: graphql-contract-structure
- name: Graphql Freelancer Profile Structure
  property_count: 11
  slug: graphql-freelancer-profile-structure
- name: Graphql Freelancer Search Response Structure
  property_count: 2
  slug: graphql-freelancer-search-response-structure
- name: Graphql Graph Ql Error Structure
  property_count: 3
  slug: graphql-graph-ql-error-structure
- name: Graphql Graph Ql Request Structure
  property_count: 3
  slug: graphql-graph-ql-request-structure
- name: Graphql Graph Ql Response Structure
  property_count: 2
  slug: graphql-graph-ql-response-structure
- name: Graphql Job Search Response Structure
  property_count: 3
  slug: graphql-job-search-response-structure
- name: Graphql Job Structure
  property_count: 11
  slug: graphql-job-structure
- name: Graphql Message Create Structure
  property_count: 1
  slug: graphql-message-create-structure
- name: Graphql Message List Response Structure
  property_count: 2
  slug: graphql-message-list-response-structure
- name: Graphql Message Structure
  property_count: 6
  slug: graphql-message-structure
- name: Graphql O Auth Token Structure
  property_count: 4
  slug: graphql-o-auth-token-structure
- name: Graphql Paging Structure
  property_count: 3
  slug: graphql-paging-structure
- name: Graphql Skill Structure
  property_count: 2
  slug: graphql-skill-structure
- name: Rest Engagement List Response Structure
  property_count: 1
  slug: rest-engagement-list-response-structure
- name: Rest Engagement Structure
  property_count: 5
  slug: rest-engagement-structure
- name: Rest Report Response Structure
  property_count: 1
  slug: rest-report-response-structure
- name: Rest Team List Response Structure
  property_count: 1
  slug: rest-team-list-response-structure
- name: Rest Team Structure
  property_count: 4
  slug: rest-team-structure
jsonld:
- class_count: 24
  name: Upwork Context
  property_count: 61
  slug: upwork-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.upwork.com over HTTP.
  name: Upwork MCP Server
  slug: upwork
modified: '2026-10-06'
name: Upwork
nav: Providers
network: true
overview: 'Upwork is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Authentication API, Contracts API, Jobs API, and 4 more. Tagged areas include Freelancing, Job, Talent, Marketplace, and Contracts.


  The Upwork catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Upwork''s developer surface includes engineering blog, authentication, documentation, developer portal, support, and 41 more developer resources.'
plans:
- name: Upwork Plans Pricing
  plan_count: 3
  slug: upwork-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Upwork Rate Limits
  slug: upwork-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Upwork — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: upwork-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Upwork API Rules
  rule_count: 74
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 3
  slug: upwork-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Upwork API Rules
  rule_count: 27
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 13
  slug: upwork-spectral-rules
scopes:
- name: Upwork Scopes
  scope_count: 9
  slug: upwork-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: base
      contribution: 1.51
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.48
  coverage:
    artifact_dirs: 34
    catalog_earned: 75.0
    catalog_earned_first_party: 0.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 33.0
    developer_ergonomics: 44.8
    discoverability: 80.0
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 50.0
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/upwork/upwork-2026-06-20T200510.png
security:
- kind: authentication
  name: Upwork Authentication
  slug: upwork-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Upwork Domain Security
  slug: upwork-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Upwork Vulnerability Disclosure
  slug: upwork-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 2
skills:
- name: upwork-manage-messages
  slug: upwork-manage-messages
  url: https://artifacts.apis.io/upwork/skills/upwork-manage-messages.md
- name: upwork-search-and-get-freelancer-profile
  slug: upwork-search-and-get-freelancer-profile
  url: https://artifacts.apis.io/upwork/skills/upwork-search-and-get-freelancer-profile.md
slug: upwork
tags:
- Freelancing
- Job
- Talent
- Marketplace
- Contracts
- Hiring
use_cases:
- description: Agencies and businesses managing a distributed freelancer workforce through programmatic contract and message access.
  name: Freelancer Management
- description: Applications tracking new job postings matching specific criteria using scheduled search queries.
  name: Job Monitoring
- description: Platforms building talent scoring, profile analysis, and market intelligence on freelancers.
  name: Talent Analytics
- description: Connecting Upwork client and contract data to CRM systems for unified client management.
  name: CRM Integration
- description: Building custom dashboards and reports from Upwork contract, billing, and engagement data.
  name: Automated Reporting
website: https://www.upwork.com/
---
