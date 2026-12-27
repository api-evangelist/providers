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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: 3-shake Agentic Access
  operation_count: 15
  slug: 3shake-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- description: 'Public API for Securify Scan, 3-shake''s automated vulnerability-diagnosis and ASM platform. A tenant creates a public API token in the console and calls the API to start a diagnosis, typically from a '
  name: Securify Scan Public API
  slug: securify-scan-public-api
- baseURL: https://cdp-server.reckoner-api.com/api/external/v1
  baseurl_source: declared
  description: The Accounts API from 3-shake — 1 operation(s) for accounts.
  name: 3-shake Accounts API
  phrasing_intents:
  - id: deleteAccount
    intent: Delete an account
    question: How do I delete an account?
  phrasing_ops: 1
  slug: 3shake-accounts-api
- baseURL: https://cdp-server.reckoner-api.com/api/external/v1
  baseurl_source: declared
  description: The Auth API from 3-shake — 1 operation(s) for auth.
  name: 3-shake Auth API
  phrasing_intents:
  - id: authTokenRefresh
    intent: Refresh an expired access token
    question: How do I get a new access token when the old one expired?
  phrasing_ops: 1
  slug: 3shake-auth-api
- baseURL: https://cdp-server.reckoner-api.com/api/external/v1
  baseurl_source: declared
  description: The Integrations API from 3-shake — 2 operation(s) for integrations.
  name: 3-shake Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List a project's connections
    question: Which connections are set up for my project?
  - id: deleteIntegration
    intent: Delete a connection
    question: How do I disconnect a service from Reckoner?
  phrasing_ops: 2
  slug: 3shake-integrations-api
- baseURL: https://cdp-server.reckoner-api.com/api/external/v1
  baseurl_source: declared
  description: The Projects API from 3-shake — 3 operation(s) for projects.
  name: 3-shake Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects I can access
    question: Which projects can I see as a team member?
  - id: getProject
    intent: Get a project's details
    question: What are the details of a project?
  - id: getProjectAccounts
    intent: List accounts in a project
    question: Which accounts belong to a project?
  phrasing_ops: 3
  slug: 3shake-projects-api
- baseURL: https://cdp-server.reckoner-api.com/api/external/v1
  baseurl_source: declared
  description: The Workflows API from 3-shake — 8 operation(s) for workflows.
  name: 3-shake Workflows API
  phrasing_intents:
  - id: runWorkflow
    intent: Run a workflow
    question: How do I kick off a workflow with specific parameters?
  - id: getWorkflowJob
    intent: Get a workflow job's result
    question: What was the outcome of a particular workflow job?
  - id: listWorkflowJobs
    intent: List a workflow's job results
    question: Which jobs have run for a workflow recently?
  - id: cancelWorkflowJobs
    intent: Cancel a running workflow job
    question: How do I stop a workflow job that is still running?
  - id: getWorkflow
    intent: Get a workflow's details
    question: What steps and settings does a workflow contain?
  - id: listWorkflows
    intent: List workflows in a project
    question: Which workflows exist in my project?
  - id: exportWorkflow
    intent: Export a workflow
    question: How do I download a workflow so I can import it elsewhere?
  - id: listWorkflowUsages
    intent: List workflow usage across projects
    question: How much have my workflows been used across projects?
  phrasing_ops: 8
  slug: 3shake-workflows-api
artifact_total: 16
asyncapis:
- description: ''
  name: 3Shake Reckoner Webhooks
  slug: 3shake-reckoner-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://3-shake.com/category/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://3-shake.com/category/news/feed/
- group: other
  href: https://artifacts.apis.io/3shake/overlays/3shake-reckoner-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/3shake-reckoner-external-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/3shake/agentic-access/3shake-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/3shake-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://3-shake.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.reckoner-api.com/reckoner-external-api.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.reckoner-api.com/hc/ja
- group: docs
  title: ''
  type: APIReference
  url: https://developers.reckoner-api.com/reckoner-external-api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.reckoner-api.com/hc/ja/articles/55143086798617
- group: operate
  title: ''
  type: Support
  url: https://reckoner.io/contact
- group: company
  title: ''
  type: Blog
  url: https://reckoner.io/rec_blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/3-shake
- group: commercial
  title: ''
  type: Pricing
  url: https://reckoner.io/price
- group: start
  title: ''
  type: SignUp
  url: https://reckoner.io/free-trial
- group: start
  title: ''
  type: Login
  url: https://cdp-console.reckoner-api.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reckoner.io/term
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3-shake.com/privacypolicy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://reckoner.io/news/feature-update/
- group: operate
  href: https://artifacts.apis.io/3shake/changelog/3shake-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/3shake-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://3-shake.com/isms/
- group: build
  href: https://artifacts.apis.io/3shake/packages/3shake-packages.yml
  title: ''
  type: Packages
  url: packages/3shake-packages.yml
- group: build
  href: https://artifacts.apis.io/3shake/packages/3shake-packages.yml
  title: ''
  type: SDKs
  url: packages/3shake-packages.yml
- group: auth
  href: https://artifacts.apis.io/3shake/authentication/3shake-authentication.yml
  title: ''
  type: Authentication
  url: authentication/3shake-authentication.yml
- group: design
  href: https://artifacts.apis.io/3shake/conventions/3shake-conventions.yml
  title: ''
  type: Conventions
  url: conventions/3shake-conventions.yml
- group: design
  href: https://artifacts.apis.io/3shake/lifecycle/3shake-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/3shake-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/3shake/conformance/3shake-conformance.yml
  title: ''
  type: Conformance
  url: conformance/3shake-conformance.yml
- group: design
  href: https://artifacts.apis.io/3shake/errors/3shake-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/3shake-problem-types.yml
- group: design
  href: https://artifacts.apis.io/3shake/data-model/3shake-data-model.yml
  title: ''
  type: DataModel
  url: data-model/3shake-data-model.yml
- group: operate
  href: https://artifacts.apis.io/3shake/rate-limits/3shake-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/3shake-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/3shake/plans/3shake-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/3shake-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/3shake/asyncapi/3shake-reckoner-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/3shake-reckoner-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/3shake/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/3shake/llms/3shake-securify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3shake-securify-llms.txt
- group: agent
  href: https://artifacts.apis.io/3shake/llms/3shake-sreake-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3shake-sreake-llms.txt
- group: auth
  href: https://artifacts.apis.io/3shake/security/3shake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3shake-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/3shake/terms/3shake-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/3shake-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/3shake/privacy/3shake-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3shake-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/3shake/compliance/3shake-compliance.yml
  title: ''
  type: Attestations
  url: compliance/3shake-compliance.yml
- group: other
  href: https://artifacts.apis.io/3shake/eligibility/3shake-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/3shake-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/3shake/data-license/3shake-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/3shake-data-license.yml
created: '2026-09-05'
description: 3-shake, Inc. (株式会社スリーシェイク) is a Tokyo-based cloud and reliability engineering company, founded in 2015, that operates four product lines. Sreake is its SRE / platform-engineering consulting and managed-operations practice for AWS, Google Cloud and Kubernetes. Reckoner is a no-code ETL and data-integration SaaS with 100+ SaaS, DWH and database connectors, a scheduling and workflow engine, and a public Reckoner External API (OpenAPI 3.0.3) for running workflows, reading job results, managing connections, projects and accounts from outside the console. Securify is a Japanese ASM and automated vulnerability-diagnosis platform covering web-application, SaaS, cloud-posture (CSPM), WordPress and SBOM scanning, with a public API for triggering diagnostics from a CI/CD pipeline and an API-diagnosis mode that scans a REST API from an uploaded OpenAPI definition. Relance is a freelance-engineer talent referral service. The company holds ISMS certification against ISO/IEC 27001:2013 and
  JIS Q 27001:2014 (registration IS 752246).
finops:
- has_sources: true
  method: derived
  name: 3-shake Finops
  primary_unit: subscription
  service_category: ''
  slug: 3shake-finops
  template: false
image: https://3-shake.com/wp-content/uploads/2020/01/20200124_OGP.jpg
layout: provider
modified: '2026-10-06'
name: 3-shake
nav: Providers
network: true
overview: '3-shake publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Auth API, Integrations API, and 3 more. Tagged areas include Company, SRE, Data Integration, ETL, and iPaaS.


  The 3-shake catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  3-shake''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 33 more developer resources.'
plans:
- name: 3-shake Plans Pricing
  plan_count: 4
  slug: 3shake-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: 3-shake Rate Limits
  slug: 3shake-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: 3-shake API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 2
  slug: 3shake-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.05
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/3shake/3shake-2026-10-11T092054.png
security:
- kind: authentication
  name: 3-shake Authentication
  slug: 3shake-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: 3-shake Domain Security
  slug: 3shake-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Audit and clean up Reckoner connections and accounts
  slug: 3shake-audit-reckoner-connections
  url: https://artifacts.apis.io/3shake/skills/3shake-audit-reckoner-connections.md
- name: Run a Reckoner workflow and wait for the result
  slug: 3shake-run-reckoner-workflow
  url: https://artifacts.apis.io/3shake/skills/3shake-run-reckoner-workflow.md
slug: 3shake
tags:
- Company
- SRE
- Data Integration
- ETL
- iPaaS
- Workflow Automation
- Vulnerability Scanning
- Attack Surface Management
- Cloud Security
- DevSecOps
- SBOM
- Kubernetes
- Japan
website: https://3-shake.com/
---
