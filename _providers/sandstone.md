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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Sandstone Agentic Access
  operation_count: 44
  slug: sandstone-agentic-access
  summary_line: 44 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.sandstone.com
  baseurl_source: declared
  description: Current user and workspace context
  name: Sandstone Auth API
  slug: sandstone-auth-api
- baseURL: https://api.sandstone.com
  baseurl_source: declared
  description: Companies and people
  name: Sandstone CRM API
  slug: sandstone-crm-api
- baseURL: https://api.sandstone.com
  baseurl_source: declared
  description: Documents and folders
  name: Sandstone Documents API
  slug: sandstone-documents-api
- baseURL: https://api.sandstone.com
  baseurl_source: declared
  description: Issues, tasks and convenience mutations
  name: Sandstone Issues API
  slug: sandstone-issues-api
- baseURL: https://api.sandstone.com
  baseurl_source: declared
  description: Issue labels
  name: Sandstone Labels API
  slug: sandstone-labels-api
- baseURL: https://api.sandstone.com
  baseurl_source: declared
  description: Schema and documentation endpoints
  name: Sandstone Meta API
  slug: sandstone-meta-api
- baseURL: https://api.sandstone.com
  baseurl_source: declared
  description: Teams and issue states
  name: Sandstone Teams API
  slug: sandstone-teams-api
- baseURL: https://api.sandstone.com
  baseurl_source: declared
  description: Conversation threads and items
  name: Sandstone Threads API
  slug: sandstone-threads-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/sandstone/agentic-access/sandstone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sandstone-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sandstone/rules/sandstone-rules.yml
  title: ''
  type: Spectral
  url: rules/sandstone-rules.yml
- group: design
  href: https://artifacts.apis.io/sandstone/json-ld/sandstone-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sandstone-context.jsonld
- group: design
  href: https://artifacts.apis.io/sandstone/vocabulary/sandstone-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sandstone-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sandstone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sandstone/data-model/sandstone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sandstone-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sandstone/changelog/sandstone-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sandstone-changelog.yml
- group: design
  href: https://artifacts.apis.io/sandstone/conventions/sandstone-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sandstone-conventions.yml
- group: design
  href: https://artifacts.apis.io/sandstone/conventions/sandstone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sandstone-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sandstone.com/security
- group: design
  href: https://artifacts.apis.io/sandstone/errors/sandstone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sandstone-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sandstone/conformance/sandstone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sandstone-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sandstone/llms/sandstone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sandstone-llms.txt
- group: agent
  href: https://artifacts.apis.io/sandstone/mcp/sandstone-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sandstone-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sandstone/well-known/sandstone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sandstone-well-known.yml
- group: other
  href: https://artifacts.apis.io/sandstone/hosts/sandstone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sandstone-hosts.yml
- group: other
  href: https://artifacts.apis.io/sandstone/vendors/sandstone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sandstone-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://sandstone.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sandstone.com/changelog
- group: auth
  href: https://artifacts.apis.io/sandstone/authentication/sandstone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sandstone-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sandstone/security/sandstone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sandstone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sandstone/security/sandstone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sandstone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sandstone/security/sandstone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sandstone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sandstone.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.sandstone.com/auth
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sandstone.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sandstone.com/documentation/getting-started/day-1-setup
- group: company
  title: ''
  type: Blog
  url: https://sandstone.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sandstone.com/pricing-roi
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sandstone.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://sandstone.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sandstone.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sandstone.com/terms-of-service
created: '2026-12-17'
description: Legal at the pace of business. Intake, knowledge management, and agentic workflows built solely for in-house legal departments. Sandstone provides a Legal Relationship Management platform that coordinates a delightful day-to-day for legal departments, enabling efficient intake, knowledge sharing, and automated workflows across the organization.
image: https://sandstone.com/og-image.png
json_schemas:
- name: CompanyDetail
  property_count: 26
  slug: sandstone-company-detail
- name: CreateDocumentUploadInput
  property_count: 7
  slug: sandstone-create-document-upload-input
- name: Issue
  property_count: 21
  slug: sandstone-issue
- name: Label
  property_count: 16
  slug: sandstone-label
- name: PersonDetail
  property_count: 23
  slug: sandstone-person-detail
- name: TeamDetail
  property_count: 12
  slug: sandstone-team-detail
jsonld:
- class_count: 50
  name: Sandstone Context
  property_count: 134
  slug: sandstone-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.sandstone.com.
  name: Sandstone MCP Server
  slug: sandstone-mcp-yml
modified: '2026-12-17'
name: Sandstone
nav: Providers
network: true
overview: 'Sandstone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, CRM API, Documents API, and 5 more. Tagged areas include Legal Tech, Artificial Intelligence, Workflow Automation, Knowledge Management, and In-House Legal.


  The Sandstone catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sandstone''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 27 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Sandstone API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 10
  slug: sandstone-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sandstone Authentication
  slug: sandstone-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sandstone Domain Security
  slug: sandstone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sandstone Vulnerability Disclosure
  slug: sandstone-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Sandstone Trust Center
  slug: sandstone-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: sandstone-fetch-thread-with-items
  slug: sandstone-fetch-thread-with-items
  url: https://artifacts.apis.io/sandstone/skills/sandstone-fetch-thread-with-items.md
- name: sandstone-label-management
  slug: sandstone-label-management
  url: https://artifacts.apis.io/sandstone/skills/sandstone-label-management.md
- name: sandstone-upload-document
  slug: sandstone-upload-document
  url: https://artifacts.apis.io/sandstone/skills/sandstone-upload-document.md
slug: sandstone
tags:
- Legal Tech
- Artificial Intelligence
- Workflow Automation
- Knowledge Management
- In-House Legal
website: https://sandstone.com
---
