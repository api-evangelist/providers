---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: Google Cloud Bigtable Agentic Access
  operation_count: 82
  slug: google-cloud-bigtable-agentic-access
  summary_line: 82 operations · 51 acting
api_count: 2
apis:
- baseURL: https://bigtableadmin.googleapis.com
  baseurl_source: declared
  description: The Cloud Bigtable Operations API from Google Cloud Bigtable — 2 operation(s) for cloud bigtable operations.
  name: Google Cloud Bigtable Cloud Bigtable Operations API
  phrasing_intents:
  - id: bigtableadmin.operations.get
    intent: Check a long-running operation
    question: Has my long-running operation finished?
  - id: bigtableadmin.operations.projects.operations.list
    intent: List long-running operations
    question: Which long-running operations have I started in a project?
  phrasing_ops: 2
  slug: google-cloud-bigtable-operations-api
- baseURL: https://bigtableadmin.googleapis.com
  baseurl_source: declared
  description: The Cloud Bigtable Projects API from Google Cloud Bigtable — 50 operation(s) for cloud bigtable projects.
  name: Google Cloud Bigtable Cloud Bigtable Projects API
  phrasing_intents:
  - id: bigtableadmin.projects.instances.delete
    intent: Delete a Bigtable instance
    question: How do I delete a Bigtable instance?
  - id: bigtableadmin.projects.instances.partialUpdateInstance
    intent: Update an instance's fields
    question: Can I change an instance's labels or edition with a partial update?
  - id: bigtableadmin.projects.instances.get
    intent: Get a Bigtable instance
    question: What type and state is a Bigtable instance?
  - id: bigtableadmin.projects.instances.update
    intent: Rename or retag a Bigtable instance
    question: Can I change the display name of an existing Bigtable instance?
  - id: bigtableadmin.projects.instances.getIamPolicy
    intent: Get an instance's IAM policy
    question: Who has access to a Bigtable instance?
  - id: bigtableadmin.projects.instances.setIamPolicy
    intent: Set an instance's IAM policy
    question: How do I replace the access policy on a Bigtable instance?
  - id: bigtableadmin.projects.instances.list
    intent: List Bigtable instances
    question: Which Bigtable instances exist in my project?
  - id: bigtableadmin.projects.instances.create
    intent: Create a Bigtable instance
    question: How do I create a new Bigtable instance?
  phrasing_ops: 80
  slug: google-cloud-bigtable-projects-api
artifact_total: 33
collections:
- collection_type: postman
  name: Google Cloud Bigtable Admin Clusters API
  slug: postman-google-cloud-bigtable-clusters-api
- collection_type: postman
  name: Google Cloud Bigtable Admin Clusters Instances API
  slug: postman-google-cloud-bigtable-instances-api
- collection_type: postman
  name: Google Cloud Bigtable Admin Clusters Tables API
  slug: postman-google-cloud-bigtable-tables-api
- collection_type: open
  name: Google Cloud Bigtable Admin API
  slug: open-cloud-bigtable
- collection_type: open
  name: Google Cloud Bigtable Admin Clusters API
  slug: open-google-cloud-bigtable-clusters-api
- collection_type: open
  name: Google Cloud Bigtable Admin Clusters Instances API
  slug: open-google-cloud-bigtable-instances-api
- collection_type: open
  name: Google Cloud Bigtable Admin Clusters Tables API
  slug: open-google-cloud-bigtable-tables-api
common:
- group: build
  href: https://artifacts.apis.io/google-cloud-bigtable/integrations/google-cloud-bigtable-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-cloud-bigtable-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-bigtable/rules/google-cloud-bigtable-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-bigtable-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-bigtable/rules/google-cloud-bigtable-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-bigtable-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-bigtable/vocabulary/google-cloud-bigtable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-bigtable-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-bigtable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-bigtable/data-model/google-cloud-bigtable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-bigtable-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-bigtable/cli/google-cloud-bigtable-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-bigtable-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-bigtable/changelog/google-cloud-bigtable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-bigtable-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-bigtable/conventions/google-cloud-bigtable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-bigtable-conventions.yml
- group: start
  href: https://artifacts.apis.io/google-cloud-bigtable/sandbox/google-cloud-bigtable-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-cloud-bigtable-sandbox.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-bigtable/lifecycle/google-cloud-bigtable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-bigtable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-bigtable/errors/google-cloud-bigtable-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-bigtable-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-bigtable/errors/google-cloud-bigtable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-bigtable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-bigtable/conformance/google-cloud-bigtable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-bigtable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-bigtable/llms/google-cloud-bigtable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-bigtable-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-bigtable/mcp/google-cloud-bigtable-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-bigtable-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-bigtable/mcp/google-cloud-bigtable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-bigtable-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-bigtable/well-known/google-cloud-bigtable-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-bigtable-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-bigtable/well-known/google-cloud-bigtable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-bigtable-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-bigtable/hosts/google-cloud-bigtable-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-bigtable-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-bigtable/packages/google-cloud-bigtable-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-bigtable-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-bigtable/packages/google-cloud-bigtable-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-bigtable-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1342111619:1794446608498703
- group: commercial
  href: https://artifacts.apis.io/google-cloud-bigtable/plans/google-cloud-bigtable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-bigtable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-bigtable/rate-limits/google-cloud-bigtable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-bigtable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-bigtable/finops/google-cloud-bigtable-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-bigtable-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-bigtable/capabilities/google-cloud-bigtable-capability-edges.yml
  title: Google Cloud Bigtable Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-bigtable-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-bigtable/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-bigtable/agentic-access/google-cloud-bigtable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-bigtable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-bigtable/security/google-cloud-bigtable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-bigtable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-bigtable/security/google-cloud-bigtable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-bigtable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-bigtable/authentication/google-cloud-bigtable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-bigtable-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-bigtable/scopes/google-cloud-bigtable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-bigtable-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/bigtable
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/bigtable/docs/quickstarts
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/bigtable/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/bigtable/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/bigtable/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/bigtable/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-bigtable/json-ld/google-cloud-bigtable-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-bigtable-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/bigtable-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-bigtable/terms/google-cloud-bigtable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-bigtable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-bigtable/eligibility/google-cloud-bigtable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-bigtable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-bigtable/ai-preferences/google-cloud-bigtable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-bigtable-ai-preferences.yml
created: '2026-03-13'
description: Google Cloud Bigtable is a fully managed, scalable NoSQL database service designed for large analytical and operational workloads. It offers consistent sub-10ms latency and seamless scalability, making it ideal for time-series data, IoT, ad tech, fintech, and machine learning applications. Bigtable integrates with popular big data tools like Hadoop, Dataflow, and Dataproc.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Bigtable Finops
  primary_unit: node-hour
  service_category: ''
  slug: google-cloud-bigtable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-bigtable.png
json_schemas:
- name: AppProfile
  property_count: 8
  slug: google-cloud-bigtable-app-profile
- name: Backup
  property_count: 11
  slug: google-cloud-bigtable-backup
- name: Instance
  property_count: 11
  slug: google-cloud-bigtable-instance
- name: ListOperationsResponse
  property_count: 3
  slug: google-cloud-bigtable-list-operations-response
- name: Operation
  property_count: 5
  slug: google-cloud-bigtable-operation
- name: Policy
  property_count: 4
  slug: google-cloud-bigtable-policy
- name: Table
  property_count: 12
  slug: google-cloud-bigtable-table
- name: Google Cloud Bigtable Instance
  property_count: 7
  slug: instance
jsonld:
- class_count: 16
  name: Google Cloud Bigtable Context
  property_count: 0
  slug: google-cloud-bigtable-context
layout: provider
mcp_servers:
- description: Remote MCP server at bigtableadmin.googleapis.com requiring OAuth; 15 tools listed.
  name: Google Cloud Bigtable remote MCP servers
  slug: google-cloud-bigtable-remote-mcp-servers
modified: '2026-05-19'
name: Google Cloud Bigtable
nav: Providers
network: true
overview: 'Google Cloud Bigtable is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Cloud Bigtable Operations API and Cloud Bigtable Projects API. Tagged areas include Bigtable, Database, Google Cloud, NoSQL, and Wide Column.


  The Google Cloud Bigtable catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Bigtable''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 45 more developer resources.'
plans:
- name: Google Cloud Bigtable Plans Pricing
  plan_count: 14
  slug: google-cloud-bigtable-plans-pricing
- name: Google Cloud Bigtable Price Estimates
  plan_count: 0
  slug: google-cloud-bigtable-price-estimates
random_paper: 8
rate_limits:
- limit_count: 5
  name: Google Cloud Bigtable Rate Limits
  slug: google-cloud-bigtable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Google Cloud Bigtable — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: google-cloud-bigtable-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Cloud Bigtable API Rules
  rule_count: 65
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 5
  slug: google-cloud-bigtable-rules
scopes:
- name: Google Cloud Bigtable Scopes
  scope_count: 3
  slug: google-cloud-bigtable-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.68
  coverage:
    artifact_dirs: 46
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 79.6
    developer_ergonomics: 78.0
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 70.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-bigtable/google-cloud-bigtable-2026-06-20T182046.png
security:
- kind: authentication
  name: Google Cloud Bigtable Authentication
  slug: google-cloud-bigtable-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Bigtable Domain Security
  slug: google-cloud-bigtable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Bigtable Vulnerability Disclosure
  slug: google-cloud-bigtable-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: create-instance-and-table
  slug: google-cloud-bigtable-create-instance-and-table
  url: https://artifacts.apis.io/google-cloud-bigtable/skills/google-cloud-bigtable-create-instance-and-table.md
- name: diagnose-hot-tablets
  slug: google-cloud-bigtable-diagnose-hot-tablets
  url: https://artifacts.apis.io/google-cloud-bigtable/skills/google-cloud-bigtable-diagnose-hot-tablets.md
- name: recover-deleted-table
  slug: google-cloud-bigtable-recover-deleted-table
  url: https://artifacts.apis.io/google-cloud-bigtable/skills/google-cloud-bigtable-recover-deleted-table.md
slug: google-cloud-bigtable
tags:
- Bigtable
- Database
- Google Cloud
- NoSQL
- Wide Column
website: https://www.google.com/
---
