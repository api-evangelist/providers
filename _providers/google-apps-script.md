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
  - finops
  - authentication
  - scopes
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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Google Apps Script Agentic Access
  operation_count: 16
  slug: google-apps-script-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 3
apis:
- baseURL: https://script.googleapis.com
  baseurl_source: declared
  description: The Processes API from Google Apps Script — 1 operation(s) for processes.
  name: Google Apps Script Processes API
  slug: google-apps-script-processes-api
- baseURL: https://script.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Apps Script — 8 operation(s) for projects.
  name: Google Apps Script Projects API
  slug: google-apps-script-projects-api
- baseURL: https://script.googleapis.com
  baseurl_source: declared
  description: The Scripts API from Google Apps Script — 1 operation(s) for scripts.
  name: Google Apps Script Scripts API
  slug: google-apps-script-scripts-api
artifact_total: 83
collections:
- collection_type: open
  name: Google Apps Script Processes API
  slug: open-google-apps-script-processes-api
- collection_type: open
  name: Google Apps Script Processes processes:listScriptProcesses API
  slug: open-google-apps-script-processes-listscriptprocesses-api
- collection_type: open
  name: Google Apps Script Processes Projects API
  slug: open-google-apps-script-projects-api
- collection_type: open
  name: Google Apps Script Processes Scripts API
  slug: open-google-apps-script-scripts-api
- collection_type: open
  name: Google Apps Script API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-apps-script/rules/google-apps-script-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-apps-script-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-apps-script/rules/google-apps-script-rules.yml
  title: ''
  type: Spectral
  url: rules/google-apps-script-rules.yml
- group: design
  href: https://artifacts.apis.io/google-apps-script/rules/google-apps-script-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-apps-script-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-apps-script/json-ld/openapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-apps-script/json-ld/google-apps-script-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-apps-script-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-apps-script/vocabulary/google-apps-script-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-apps-script-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-apps-script/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-apps-script/data-model/google-apps-script-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-apps-script-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-apps-script/cli/google-apps-script-cli.yml
  title: ''
  type: CLI
  url: cli/google-apps-script-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-apps-script/changelog/google-apps-script-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-apps-script-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-apps-script/conventions/google-apps-script-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-apps-script-conventions.yml
- group: auth
  href: https://artifacts.apis.io/google-apps-script/authentication/google-apps-script-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-apps-script-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-apps-script/scopes/google-apps-script-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-apps-script-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/apps-script/guides/support/sunset
- group: operate
  title: ''
  type: StatusPage
  url: https://www.google.com/appsstatus/dashboard/
- group: design
  href: https://artifacts.apis.io/google-apps-script/lifecycle/google-apps-script-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-apps-script-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-apps-script/conformance/google-apps-script-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-apps-script-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-apps-script/llms/google-apps-script-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-apps-script-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-apps-script/well-known/google-apps-script-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-apps-script-security.txt
- group: agent
  href: https://artifacts.apis.io/google-apps-script/well-known/google-apps-script-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-apps-script-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-apps-script/hosts/google-apps-script-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-apps-script-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-apps-script/packages/google-apps-script-packages.yml
  title: ''
  type: Packages
  url: packages/google-apps-script-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-16334756:1794444110094067
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-apps-script/overview
- group: operate
  href: https://artifacts.apis.io/google-apps-script/rate-limits/google-apps-script-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-apps-script-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-apps-script/finops/google-apps-script-finops.yml
  title: ''
  type: FinOps
  url: finops/google-apps-script-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-apps-script/agentic-access/google-apps-script-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-apps-script-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-apps-script/security/google-apps-script-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-apps-script-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-apps-script/security/google-apps-script-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-apps-script-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/apps-script/api/concepts
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: design
  href: https://artifacts.apis.io/google-apps-script/json-ld/json-ld.jsonld
  title: ''
  type: JSONLD
  url: json-ld/json-ld.jsonld
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: build
  title: ''
  type: SDKs
  url: https://developers.google.com/apps-script/api/quickstart/nodejs
- group: build
  title: ''
  type: CLI
  url: https://developers.google.com/apps-script/guides/clasp
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/apps-script/reference
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/apps-script/support
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/apps-script/api/reference/rest
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/apps-script
- group: design
  href: https://artifacts.apis.io/google-apps-script/rules/google-apps-script-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/google-apps-script-spectral-rules.yml
created: '2026-03-13'
description: The Apps Script API provides programmatic access to manage Google Apps Script projects, deployments, and executions. It enables creating and updating script projects, managing project versions and deployments, monitoring script processes, and remotely executing Apps Script functions. The API is essential for automating Apps Script project management and integrating script execution into external applications.
examples:
- key_count: 2
  name: Openapi Content Example
  slug: openapi-content-example
- key_count: 2
  name: Openapi Create Project Request Example
  slug: openapi-create-project-request-example
- key_count: 4
  name: Openapi Deployment Config Example
  slug: openapi-deployment-config-example
- key_count: 2
  name: Openapi Deployment Example
  slug: openapi-deployment-example
- key_count: 4
  name: Openapi Execution Request Example
  slug: openapi-execution-request-example
- key_count: 5
  name: Openapi File Example
  slug: openapi-file-example
- key_count: 2
  name: Openapi List Deployments Response Example
  slug: openapi-list-deployments-response-example
- key_count: 2
  name: Openapi List Processes Response Example
  slug: openapi-list-processes-response-example
- key_count: 2
  name: Openapi List Versions Response Example
  slug: openapi-list-versions-response-example
- key_count: 3
  name: Openapi Metrics Example
  slug: openapi-metrics-example
- key_count: 3
  name: Openapi Operation Example
  slug: openapi-operation-example
- key_count: 6
  name: Openapi Process Example
  slug: openapi-process-example
- key_count: 6
  name: Openapi Project Example
  slug: openapi-project-example
- key_count: 0
  name: Openapi Update Deployment Request Example
  slug: openapi-update-deployment-request-example
- key_count: 4
  name: Openapi Version Example
  slug: openapi-version-example
features:
- Create and manage Apps Script projects programmatically
- Deploy script projects as web apps, add-ons, and API executables
- Remotely execute Apps Script functions from external applications
- Monitor script execution processes and metrics
- Version management with immutable snapshots of script code
finops:
- has_sources: false
  method: generated
  name: Google Apps Script Finops
  primary_unit: request
  service_category: API
  slug: google-apps-script-finops
  template: true
image: /assets/icons/google-apps-script.png
integrations:
- Google Workspace apps including Sheets, Docs, Slides, Gmail, and Calendar
- Google Cloud Platform services for extended functionality
- External REST APIs via Apps Script UrlFetchApp service
- Google Drive for document and file management automation
- clasp CLI for local development and version control workflows
json_schemas:
- name: Content
  property_count: 2
  slug: openapi-content
- name: CreateProjectRequest
  property_count: 2
  slug: openapi-create-project-request
- name: DeploymentConfig
  property_count: 4
  slug: openapi-deployment-config
- name: Deployment
  property_count: 2
  slug: openapi-deployment
- name: ExecutionRequest
  property_count: 4
  slug: openapi-execution-request
- name: File
  property_count: 5
  slug: openapi-file
- name: ListDeploymentsResponse
  property_count: 2
  slug: openapi-list-deployments-response
- name: ListProcessesResponse
  property_count: 2
  slug: openapi-list-processes-response
- name: ListVersionsResponse
  property_count: 2
  slug: openapi-list-versions-response
- name: Metrics
  property_count: 3
  slug: openapi-metrics
- name: Operation
  property_count: 3
  slug: openapi-operation
- name: Process
  property_count: 6
  slug: openapi-process
- name: Project
  property_count: 6
  slug: openapi-project
- name: UpdateDeploymentRequest
  property_count: 0
  slug: openapi-update-deployment-request
- name: Version
  property_count: 4
  slug: openapi-version
json_structures:
- name: Openapi Content Structure
  property_count: 2
  slug: openapi-content-structure
- name: Openapi Create Project Request Structure
  property_count: 2
  slug: openapi-create-project-request-structure
- name: Openapi Deployment Config Structure
  property_count: 4
  slug: openapi-deployment-config-structure
- name: Openapi Deployment Structure
  property_count: 2
  slug: openapi-deployment-structure
- name: Openapi Execution Request Structure
  property_count: 4
  slug: openapi-execution-request-structure
- name: Openapi File Structure
  property_count: 5
  slug: openapi-file-structure
- name: Openapi List Deployments Response Structure
  property_count: 2
  slug: openapi-list-deployments-response-structure
- name: Openapi List Processes Response Structure
  property_count: 2
  slug: openapi-list-processes-response-structure
- name: Openapi List Versions Response Structure
  property_count: 2
  slug: openapi-list-versions-response-structure
- name: Openapi Metrics Structure
  property_count: 3
  slug: openapi-metrics-structure
- name: Openapi Operation Structure
  property_count: 3
  slug: openapi-operation-structure
- name: Openapi Process Structure
  property_count: 6
  slug: openapi-process-structure
- name: Openapi Project Structure
  property_count: 6
  slug: openapi-project-structure
- name: Openapi Update Deployment Request Structure
  property_count: 0
  slug: openapi-update-deployment-request-structure
- name: Openapi Version Structure
  property_count: 4
  slug: openapi-version-structure
jsonld:
- class_count: 15
  name: Google Apps Script Context
  property_count: 35
  slug: google-apps-script-context
- class_count: 4
  name: Json Ld Context
  property_count: 5
  slug: json-ld
- class_count: 0
  name: Openapi Context
  property_count: 0
  slug: openapi-context
layout: provider
modified: '2026-05-19'
name: Google Apps Script
nav: Providers
network: true
overview: 'Google Apps Script is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Processes API, Projects API, and Scripts API. Tagged areas include Apps Script, Automation, Deployment, Google, and Google Workspace.


  The Google Apps Script catalog on APIs.io includes 3 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Apps Script''s developer surface includes CLI, changelog, authentication, sandbox, getting-started guide, documentation, support, and 37 more developer resources.'
plans:
- name: Google Apps Script Plans Pricing
  plan_count: 0
  slug: google-apps-script-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 16
  name: Google Apps Script Rate Limits
  slug: google-apps-script-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Apps Script — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-apps-script-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Google Apps Script API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: google-apps-script-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Google Apps Script API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 5
  slug: google-apps-script-spectral-rules
scopes:
- name: Google Apps Script Scopes
  scope_count: 18
  slug: google-apps-script-scopes
  summary_line: 18 scopes
score:
  band: strong
  composite: 66.1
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
    base: 62.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.07
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.4
    catalog_earned_first_party: 12.0
    catalog_gap: 37.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 73.6
    developer_ergonomics: 79.7
    discoverability: 89.3
    operational_transparency: 78.6
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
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
screenshot: https://apis.io/screenshots/google-apps-script/google-apps-script-2026-06-20T182017.png
security:
- kind: authentication
  name: Google Apps Script Authentication
  slug: google-apps-script-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Google Apps Script Domain Security
  slug: google-apps-script-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Apps Script Vulnerability Disclosure
  slug: google-apps-script-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: deploy-and-run-apps-script
  slug: google-apps-script-deploy-and-run
  url: https://artifacts.apis.io/google-apps-script/skills/google-apps-script-deploy-and-run.md
slug: google-apps-script
tags:
- Apps Script
- Automation
- Deployment
- Google
- Google Workspace
- Scripting
use_cases:
- Automating Google Workspace workflows across Sheets, Docs, and Gmail
- Building custom add-ons and integrations for Google Workspace
- Managing script deployments across development and production environments
- Monitoring script execution health and performance metrics
- Integrating Apps Script automation into CI/CD pipelines
website: https://www.google.com/
---
