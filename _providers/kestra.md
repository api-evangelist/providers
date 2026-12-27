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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Kestra Agentic Access
  operation_count: 19
  slug: kestra-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 1
apis:
- description: The Kestra Enterprise API extends the open-source API with additional endpoints for enterprise features including authentication, RBAC, audit logging, multi-tenancy, SSO, and advanced governance capab
  name: Kestra Enterprise API
  slug: enterprise-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: Trigger and inspect workflow executions.
  name: Kestra Executions API
  phrasing_intents:
  - id: searchExecutions
    intent: List flow executions
    question: Which flows ran in a namespace last week?
  - id: triggerExecution
    intent: Run a flow now
    question: How do I kick off a flow immediately instead of waiting for a trigger?
  - id: getExecution
    intent: Get a flow execution
    question: What happened in one specific flow run?
  - id: getExecutionLogs
    intent: Get logs for a flow execution
    question: Where do I see the logs for a failed flow run?
  phrasing_ops: 4
  slug: kestra-executions-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: Manage namespace files.
  name: Kestra Files API
  phrasing_intents:
  - id: listNamespaceFiles
    intent: List files in a namespace
    question: What files are stored in a Kestra namespace?
  - id: downloadNamespaceFile
    intent: Download a file from a namespace
    question: How do I download a file stored in a namespace?
  - id: uploadNamespaceFile
    intent: Upload a file to a namespace
    question: How do I upload a file into a namespace?
  phrasing_ops: 3
  slug: kestra-files-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: Manage flow definitions.
  name: Kestra Flows API
  phrasing_intents:
  - id: searchFlows
    intent: Search flow definitions
    question: Which workflow definitions exist in a namespace?
  - id: createFlow
    intent: Create a flow definition
    question: How do I define a new workflow?
  - id: getFlow
    intent: Get a flow definition
    question: What steps does a particular workflow contain?
  - id: updateFlow
    intent: Update a flow definition
    question: Can I change the steps of an existing workflow?
  - id: deleteFlow
    intent: Delete a flow definition
    question: How do I remove a workflow definition?
  phrasing_ops: 5
  slug: kestra-flows-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: Manage namespaces.
  name: Kestra Namespaces API
  phrasing_intents:
  - id: listNamespaces
    intent: List namespaces
    question: Which namespaces exist in Kestra?
  - id: getNamespace
    intent: Get a namespace
    question: What is configured in a particular namespace?
  phrasing_ops: 2
  slug: kestra-namespaces-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: Manage and test triggers.
  name: Kestra Triggers API
  phrasing_intents:
  - id: searchTriggers
    intent: List triggers
    question: Which triggers are available to start workflows?
  phrasing_ops: 1
  slug: kestra-triggers-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: Manage namespace-scoped key-value pairs.
  name: Kestra KV Store API
  phrasing_intents:
  - id: listKv
    intent: List key-value entries in a namespace
    question: Which key-value pairs are stored in a Kestra namespace?
  - id: getKv
    intent: Get a key-value entry
    question: How do I read a stored value by its key?
  - id: setKv
    intent: Set a key-value entry
    question: How do I store a value under a key in a namespace?
  - id: deleteKv
    intent: Delete a key-value entry
    question: How do I remove a stored key-value pair?
  phrasing_ops: 4
  slug: kestra-kv-store-api
artifact_total: 23
collections:
- collection_type: open
  name: Kestra Open Source REST Executions API
  slug: open-kestra-executions-api
- collection_type: open
  name: Kestra Open Source REST Executions Files API
  slug: open-kestra-files-api
- collection_type: open
  name: Kestra Open Source REST Executions Flows API
  slug: open-kestra-flows-api
- collection_type: open
  name: Kestra Open Source REST Executions KVStore API
  slug: open-kestra-kvstore-api
- collection_type: open
  name: Kestra Open Source REST Executions Namespaces API
  slug: open-kestra-namespaces-api
- collection_type: open
  name: Kestra Open Source REST Executions Triggers API
  slug: open-kestra-triggers-api
- collection_type: open
  name: Kestra Open Source REST API
  slug: open-kestra
common:
- group: commercial
  href: https://artifacts.apis.io/kestra/plans/kestra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kestra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kestra/rate-limits/kestra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kestra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kestra/finops/kestra-finops.yml
  title: ''
  type: FinOps
  url: finops/kestra-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.kestra.io/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kestra-io/kestra/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/kestra-io/kestra/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/kestra-io/kestra/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/kestra-io/kestra/blob/develop/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/kestra-io/kestra/blob/develop/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/kestra-io/kestra/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/kestra/agentic-access/kestra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kestra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kestra/security/kestra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kestra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kestra/security/kestra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kestra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kestra/authentication/kestra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kestra-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kestra
- group: start
  title: Kestra Website
  type: Portal
  url: https://kestra.io/
- group: docs
  title: Kestra Documentation
  type: Documentation
  url: https://kestra.io/docs
- group: start
  title: Kestra Quickstart Guide
  type: GettingStarted
  url: https://kestra.io/docs/quickstart
- group: learn
  title: Kestra Tutorial
  type: Tutorials
  url: https://kestra.io/docs/tutorial
- group: docs
  title: Kestra API Reference
  type: APIReference
  url: https://kestra.io/docs/api-reference
- group: docs
  title: Kestra Open Source API Reference
  type: APIReference
  url: https://kestra.io/docs/api-reference/open-source
- group: auth
  title: Kestra Enterprise API Authentication
  type: Authentication
  url: https://kestra.io/docs/enterprise/auth/api
- group: build
  title: Kestra SDKs
  type: SDKs
  url: https://kestra.io/docs/api-reference/kestra-sdk
- group: company
  title: Kestra Blog
  type: Blog
  url: https://kestra.io/blogs
- group: operate
  title: Kestra Changelog
  type: ChangeLog
  url: https://kestra.io/docs/changelog
- group: commercial
  title: Kestra Pricing
  type: Pricing
  url: https://kestra.io/pricing
- group: operate
  title: Kestra Support
  type: Support
  url: https://support.kestra.io/hc/en-us
- group: operate
  title: Kestra Community
  type: Community
  url: https://kestra.io/community
- group: operate
  title: Kestra FAQ
  type: FAQ
  url: https://kestra.io/faq
- group: build
  title: Kestra GitHub Organization
  type: GitHubOrganization
  url: https://github.com/kestra-io
- group: build
  title: Kestra GitHub Repository
  type: GitHubRepository
  url: https://github.com/kestra-io/kestra
- group: build
  title: Kestra Plugins
  type: Integrations
  url: https://kestra.io/plugins/
- group: other
  title: Kestra Terraform Provider
  type: Terraform
  url: https://kestra.io/docs/terraform
- group: commercial
  title: Kestra Privacy Policy
  type: PrivacyPolicy
  url: https://kestra.io/privacy-policy
- group: commercial
  title: Kestra Terms of Service
  type: TermsOfService
  url: https://kestra.io/terms-and-services
- group: operate
  title: Kestra Contact
  type: Contact
  url: https://kestra.io/contact-us
- group: other
  title: Kestra API-First Architecture
  type: Features
  url: https://kestra.io/features/api-first
- group: agent
  title: ''
  type: LlmsText
  url: https://kestra.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/kestra/terms/kestra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kestra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kestra/privacy/kestra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kestra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kestra/eligibility/kestra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kestra-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kestra/data-license/kestra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kestra-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kestra-io/agent-skills
created: '2026-03-03'
description: Kestra is a declarative workflow orchestration platform where pipelines are defined in YAML, combining visual and code-first approaches.
finops:
- has_sources: true
  method: derived
  name: Kestra Finops
  primary_unit: ''
  service_category: ''
  slug: kestra-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kestra.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.kestra.io over HTTP; 12 tools listed.
  name: Kestra MCP Server
  slug: kestra
modified: '2026-04-28'
name: Kestra
nav: Providers
network: true
overview: 'Kestra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Executions API, Files API, Flows API, and 4 more. Tagged areas include Automation, Data Pipeline, Event-Driven, Orchestration, and Workflows.


  The Kestra catalog on APIs.io includes 1 Spectral governance ruleset.


  Kestra''s developer surface includes authentication, developer portal, documentation, getting-started guide, API reference, engineering blog, changelog, and 36 more developer resources.'
plans:
- name: Kestra Plans Pricing
  plan_count: 3
  slug: kestra-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Kestra Rate Limits
  slug: kestra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Kestra API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: kestra-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: base
      contribution: 4.86
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.47
  coverage:
    artifact_dirs: 27
    catalog_earned: 46.5
    catalog_earned_first_party: 12.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 13.6
    contract_quality: 49.7
    developer_ergonomics: 64.4
    discoverability: 58.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kestra/kestra-2026-06-20T184000.png
security:
- kind: authentication
  name: Kestra Authentication
  slug: kestra-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kestra Domain Security
  slug: kestra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Kestra Trust Center
  slug: kestra-trust-center
  summary_line: SOC 2, ISO 27001
slug: kestra
tags:
- Automation
- Data Pipeline
- Event-Driven
- Orchestration
- Workflows
website: https://www.kestra.io/
---
