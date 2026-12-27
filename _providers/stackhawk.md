---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: StackHawk Agentic Access
  operation_count: 54
  slug: stackhawk-agentic-access
  summary_line: 54 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Token management and login
  name: StackHawk Api Authentication API
  phrasing_intents:
  - id: login
    intent: Get a JWT access token with an API key
    question: How do I get a JWT access token to call the StackHawk API?
  - id: refreshToken
    intent: Refresh an expired JWT access token
    question: Can I renew my JWT token before it expires?
  phrasing_ops: 2
  slug: stackhawk-api-authentication-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Manage applications and environments
  name: StackHawk Applications API
  phrasing_intents:
  - id: createApplication
    intent: Create an application
    question: How do I add a new application to an organization?
  - id: listApplications
    intent: List applications in an organization
    question: Which applications exist in my organization?
  - id: listApplicationsV2
    intent: List applications (v2)
    question: Can I page through an organization's applications with the v2 endpoint?
  - id: getApplication
    intent: Get an application
    question: How do I view the details of one application?
  - id: updateApplication
    intent: Update an application's settings
    question: Can I rename an application or change its description?
  - id: deleteApplication
    intent: Delete an application
    question: How do I remove an application from my organization?
  - id: createEnvironment
    intent: Create an environment for an application
    question: How do I add a new environment to an application?
  - id: listEnvironments
    intent: List an application's environments
    question: Which environments are defined for an application?
  phrasing_ops: 11
  slug: stackhawk-applications-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Organization-level configurations
  name: StackHawk Global Configuration API
  phrasing_intents:
  - id: getGlobalConfiguration
    intent: Get an organization global configuration
    question: How do I read an organization-level configuration setting by name?
  phrasing_ops: 1
  slug: stackhawk-global-configuration-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: OpenAPI spec uploads and mapping
  name: StackHawk Hosted OAS API
  phrasing_intents:
  - id: uploadOpenAPISpec
    intent: Upload an OpenAPI spec for an app
    question: How do I upload an OpenAPI spec file for an application?
  - id: getOASMapping
    intent: Get an app's OpenAPI spec mapping
    question: Which OpenAPI spec is mapped to an application?
  - id: mapOASSpec
    intent: Map an OpenAPI spec to an app
    question: How do I attach an OpenAPI spec to an application?
  phrasing_ops: 3
  slug: stackhawk-hosted-oas-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Team creation and member assignment
  name: StackHawk Organization Teams API
  phrasing_intents:
  - id: createTeam
    intent: Create a team in an organization
    question: How do I create a new team for my organization?
  - id: listTeams
    intent: List teams in an organization
    question: Which teams exist in my organization?
  - id: getTeam
    intent: Get a team's details
    question: What are the details of a specific team?
  - id: updateTeam
    intent: Rename or update a team
    question: Can I rename an existing team?
  - id: deleteTeam
    intent: Delete a team
    question: How do I remove a team from my organization?
  - id: updateTeamApplications
    intent: Assign applications to a team
    question: How do I give a team access to specific applications?
  - id: findTeamsForUser
    intent: List teams a user belongs to
    question: Which teams is a particular user a member of?
  phrasing_ops: 7
  slug: stackhawk-organization-teams-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Member management and audit logs
  name: StackHawk Organizations API
  phrasing_intents:
  - id: listMembers
    intent: List an organization's members
    question: Who are the members of my organization?
  - id: getAuditHistory
    intent: Get an organization's audit history
    question: What has changed in my organization recently?
  phrasing_ops: 2
  slug: stackhawk-organizations-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Scan command control
  name: StackHawk Perch API
  phrasing_intents:
  - id: requestPerchScan
    intent: Trigger a Perch scan
    question: How do I kick off a Perch scan from my CI/CD pipeline?
  - id: getPerchScanStatus
    intent: Check a Perch scan's status
    question: Has my Perch scan finished yet?
  phrasing_ops: 2
  slug: stackhawk-perch-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Profile scan analysis
  name: StackHawk Profile Scans API
  phrasing_intents:
  - id: getProfileScan
    intent: Get a profile scan result
    question: What profile scan results exist for an application environment?
  - id: requestProfileAnalysis
    intent: Request a profile analysis
    question: How do I kick off a new profile analysis for an environment?
  phrasing_ops: 2
  slug: stackhawk-profile-scans-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Scan report generation
  name: StackHawk Reports API
  phrasing_intents:
  - id: getScanReport
    intent: Download a generated scan report
    question: How do I download the report that was already generated for a scan?
  - id: requestReport
    intent: Request generation of a scan report
    question: How do I trigger report generation for a scan that has results but no report yet?
  phrasing_ops: 2
  slug: stackhawk-reports-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Repository management
  name: StackHawk Repositories API
  phrasing_intents:
  - id: listRepositories
    intent: List an organization's repositories
    question: Which repositories are registered with my organization?
  - id: createRepository
    intent: Register a new repository
    question: How do I add a new GitHub repo to my organization?
  - id: getRepository
    intent: Get a repository's details
    question: What are the details of a specific repository?
  - id: updateRepository
    intent: Update a repository's configuration
    question: Can I change the name or URL of an existing repository?
  - id: deleteRepository
    intent: Remove a repository
    question: How do I unregister a repository from my organization?
  phrasing_ops: 5
  slug: stackhawk-repositories-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Scan configuration file management
  name: StackHawk Scan Configuration API
  phrasing_intents:
  - id: getApplicationConfig
    intent: Get one application's scan config by hash
    question: How do I fetch a specific scan configuration for an application?
  - id: getScanConfiguration
    intent: Get an application's current scan configuration
    question: What scan settings is one of my applications currently using?
  - id: updateScanConfiguration
    intent: Update an application's scan configuration
    question: How do I change the scan settings for an application?
  - id: listOrgScanConfigurations
    intent: List an organization's scan configurations
    question: Which scan configurations exist across my organization?
  - id: createOrgScanConfiguration
    intent: Create an organization scan configuration
    question: How do I add a new scan configuration at the organization level?
  phrasing_ops: 5
  slug: stackhawk-scan-configuration-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Security policy management
  name: StackHawk Scan Policies API
  phrasing_intents:
  - id: listScanPolicies
    intent: List an organization's scan policies
    question: Which scan policies are configured for my organization?
  - id: createScanPolicy
    intent: Create a scan policy
    question: How do I create a new scan policy for an organization?
  - id: getScanPolicy
    intent: Get a scan policy
    question: What rules does a particular scan policy contain?
  - id: updateScanPolicy
    intent: Update a scan policy
    question: Can I change the rules of an existing scan policy?
  - id: deleteScanPolicy
    intent: Delete a scan policy
    question: How do I remove a scan policy from an organization?
  phrasing_ops: 5
  slug: stackhawk-scan-policies-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Scan result reporting and findings
  name: StackHawk Scan Results API
  phrasing_intents:
  - id: listScans
    intent: List scans for an environment
    question: What scans have run against my staging environment?
  - id: getScan
    intent: Get one scan's details
    question: How do I see the details of a single scan?
  - id: deleteScan
    intent: Delete a scan and its findings
    question: Can I delete a scan and all of its findings?
  - id: listFindings
    intent: List findings from a scan
    question: Which vulnerabilities did a scan find?
  - id: getFinding
    intent: Get one finding's details
    question: How do I see the details of a single vulnerability?
  phrasing_ops: 5
  slug: stackhawk-scan-results-api
- baseURL: https://api.stackhawk.com
  baseurl_source: declared
  description: Authenticated user information
  name: StackHawk User API
  phrasing_intents:
  - id: getUser
    intent: Get my user profile
    question: Which user am I authenticated as?
  - id: updateUser
    intent: Update my user profile
    question: How do I change my name in StackHawk?
  phrasing_ops: 2
  slug: stackhawk-user-api
artifact_total: 60
collections:
- collection_type: postman
  name: StackHawk Api Authentication API
  slug: postman-stackhawk-api-authentication-api
- collection_type: postman
  name: StackHawk Api Authentication Applications API
  slug: postman-stackhawk-applications-api
- collection_type: postman
  name: StackHawk Api Authentication Global Configuration API
  slug: postman-stackhawk-global-configuration-api
- collection_type: postman
  name: StackHawk Api Authentication Hosted OAS API
  slug: postman-stackhawk-hosted-oas-api
- collection_type: postman
  name: StackHawk Api Authentication Organization Teams API
  slug: postman-stackhawk-organization-teams-api
- collection_type: postman
  name: StackHawk Api Authentication Organizations API
  slug: postman-stackhawk-organizations-api
- collection_type: postman
  name: StackHawk Api Authentication Perch API
  slug: postman-stackhawk-perch-api
- collection_type: postman
  name: StackHawk Api Authentication Profile Scans API
  slug: postman-stackhawk-profile-scans-api
- collection_type: postman
  name: StackHawk Api Authentication Reports API
  slug: postman-stackhawk-reports-api
- collection_type: postman
  name: StackHawk Api Authentication Repositories API
  slug: postman-stackhawk-repositories-api
- collection_type: postman
  name: StackHawk Api Authentication Scan Configuration API
  slug: postman-stackhawk-scan-configuration-api
- collection_type: postman
  name: StackHawk Api Authentication Scan Policies API
  slug: postman-stackhawk-scan-policies-api
- collection_type: postman
  name: StackHawk Api Authentication Scan Results API
  slug: postman-stackhawk-scan-results-api
- collection_type: postman
  name: StackHawk Api Authentication User API
  slug: postman-stackhawk-user-api
- collection_type: open
  name: StackHawk Api Authentication API
  slug: open-stackhawk-api-authentication-api
- collection_type: open
  name: StackHawk Api Authentication Applications API
  slug: open-stackhawk-applications-api
- collection_type: open
  name: StackHawk Api Authentication Global Configuration API
  slug: open-stackhawk-global-configuration-api
- collection_type: open
  name: StackHawk Api Authentication Hosted OAS API
  slug: open-stackhawk-hosted-oas-api
- collection_type: open
  name: StackHawk Api Authentication Organization Teams API
  slug: open-stackhawk-organization-teams-api
- collection_type: open
  name: StackHawk Api Authentication Organizations API
  slug: open-stackhawk-organizations-api
- collection_type: open
  name: StackHawk Api Authentication Perch API
  slug: open-stackhawk-perch-api
- collection_type: open
  name: StackHawk Api Authentication Profile Scans API
  slug: open-stackhawk-profile-scans-api
- collection_type: open
  name: StackHawk Api Authentication Reports API
  slug: open-stackhawk-reports-api
- collection_type: open
  name: StackHawk Api Authentication Repositories API
  slug: open-stackhawk-repositories-api
- collection_type: open
  name: StackHawk Api Authentication Scan Configuration API
  slug: open-stackhawk-scan-configuration-api
- collection_type: open
  name: StackHawk Api Authentication Scan Policies API
  slug: open-stackhawk-scan-policies-api
- collection_type: open
  name: StackHawk Api Authentication Scan Results API
  slug: open-stackhawk-scan-results-api
- collection_type: open
  name: StackHawk Api Authentication User API
  slug: open-stackhawk-user-api
- collection_type: open
  name: StackHawk API
  slug: open-stackhawk
common:
- group: commercial
  href: https://artifacts.apis.io/stackhawk/plans/stackhawk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackhawk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stackhawk/rate-limits/stackhawk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stackhawk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stackhawk/finops/stackhawk-finops.yml
  title: ''
  type: FinOps
  url: finops/stackhawk-finops.yml
- group: other
  href: https://artifacts.apis.io/stackhawk/capabilities/stackhawk-capability-edges.yml
  title: StackHawk Business Capability Map
  type: CapabilityMap
  url: capabilities/stackhawk-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/stackhawk/overview
- group: agent
  href: https://artifacts.apis.io/stackhawk/agentic-access/stackhawk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stackhawk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stackhawk/security/stackhawk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stackhawk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stackhawk/security/stackhawk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stackhawk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stackhawk/security/stackhawk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackhawk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stackhawk/authentication/stackhawk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackhawk-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stackhawk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stackhawk
- group: company
  title: StackHawk Website
  type: Website
  url: https://www.stackhawk.com/
- group: docs
  title: StackHawk Documentation
  type: Documentation
  url: https://docs.stackhawk.com/
- group: docs
  title: API Reference
  type: APIReference
  url: https://apidocs.stackhawk.com/docs
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://docs.stackhawk.com/
- group: company
  title: StackHawk Blog
  type: Blog
  url: https://www.stackhawk.com/blog/
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://docs.stackhawk.com/changelog.html
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.stackhawk.com/pricing/
- group: start
  title: StackHawk App
  type: Login
  url: https://app.stackhawk.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.stackhawk.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackhawk/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackhawk/agent-skills-marketplace
created: '2025-01-08'
description: StackHawk is an application and API security testing platform that helps engineering teams find, triage, and fix security vulnerabilities in their APIs and web applications. It provides Dynamic Application Security Testing (DAST) with deep OpenAPI spec integration, CI/CD pipeline automation, AI-powered spec generation, and an AppSec Intelligence platform for program-level visibility across the software development lifecycle.
examples:
- key_count: 4
  name: StackHawk List Findings Example
  slug: stackhawk-list-findings-example
finops:
- has_sources: true
  method: derived
  name: StackHawk Finops
  primary_unit: user
  service_category: ''
  slug: stackhawk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stackhawk.png
json_schemas:
- name: StackHawk Security Finding
  property_count: 7
  slug: stackhawk-finding
- name: StackHawk Scan
  property_count: 7
  slug: stackhawk-scan
json_structures:
- name: StackHawk Scan Structure
  property_count: 0
  slug: stackhawk-scan-structure
jsonld:
- class_count: 9
  name: Stackhawk Context
  property_count: 4
  slug: stackhawk-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.stackhawk.com over HTTP.
  name: StackHawk MCP Server
  slug: stackhawk
modified: '2026-05-19'
name: StackHawk
nav: Providers
network: true
overview: 'StackHawk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Api Authentication API, Applications API, Global Configuration API, and 11 more. Tagged areas include API Security, Application Security, DAST, Security Testing, and Vulnerability Management.


  The StackHawk catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  StackHawk''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, changelog, pricing, and 16 more developer resources.'
plans:
- name: StackHawk Plans Pricing
  plan_count: 2
  slug: stackhawk-plans-pricing
- name: StackHawk Price Estimates
  plan_count: 0
  slug: stackhawk-price-estimates
random_paper: 1
rate_limits:
- limit_count: 5
  name: StackHawk Rate Limits
  slug: stackhawk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: StackHawk — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: stackhawk-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: StackHawk API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: stackhawk-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.03
  coverage:
    artifact_dirs: 30
    catalog_earned: 62.3
    catalog_earned_first_party: 8.0
    catalog_gap: 52.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 9.8
    contract_quality: 58.1
    developer_ergonomics: 45.8
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stackhawk/stackhawk-2026-06-20T194446.png
security:
- kind: authentication
  name: StackHawk Authentication
  slug: stackhawk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: StackHawk Domain Security
  slug: stackhawk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StackHawk Vulnerability Disclosure
  slug: stackhawk-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: StackHawk Trust Center
  slug: stackhawk-trust-center
  summary_line: SOC 2
slug: stackhawk
tags:
- API Security
- Application Security
- DAST
- Security Testing
- Vulnerability Management
website: https://www.stackhawk.com/
---
