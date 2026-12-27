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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: Google Cloud Run Agentic Access
  operation_count: 59
  slug: google-cloud-run-agentic-access
  summary_line: 59 operations · 32 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://run.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Run — 2 operation(s) for projects.
  name: Google Cloud Run Projects API
  phrasing_intents:
  - id: run.projects.locations.exportImage
    intent: Export a resource's image to Artifact Registry
    question: How do I push a Cloud Run resource's container image out to a repository?
  - id: run.projects.locations.exportMetadata
    intent: Export customer metadata for a resource
    question: Can I export the customer metadata generated for a Cloud Run resource?
  - id: run.projects.locations.exportProjectMetadata
    intent: Export customer metadata for a project
    question: Can I export customer metadata for my whole project?
  - id: run.projects.locations.exportImageMetadata
    intent: Export image metadata for a resource
    question: Can I export the image metadata for a Cloud Run resource?
  - id: run.projects.locations.services.list
    intent: List Cloud Run services in a location
    question: Which Cloud Run services exist in my project and location?
  - id: run.projects.locations.services.create
    intent: Create a Cloud Run service
    question: How do I create a new Cloud Run service in a location?
  - id: run.projects.locations.services.setIamPolicy
    intent: Set the IAM policy on a service
    question: How do I change who has access to a Cloud Run service?
  - id: run.projects.locations.services.getIamPolicy
    intent: Get the IAM policy on a service
    question: What access policy is currently in effect for a Cloud Run service?
  phrasing_ops: 59
  slug: google-cloud-run-projects-api
artifact_total: 21
collections:
- collection_type: postman
  name: Google Cloud Run Admin Jobs API
  slug: postman-google-cloud-run-jobs-api
- collection_type: postman
  name: Google Cloud Run Admin Jobs Projects API
  slug: postman-google-cloud-run-projects-api
- collection_type: postman
  name: Google Cloud Run Admin Jobs Revisions API
  slug: postman-google-cloud-run-revisions-api
- collection_type: open
  name: Google Cloud Run Admin Jobs API
  slug: open-google-cloud-run-jobs-api
- collection_type: open
  name: Google Cloud Run Admin Jobs Projects API
  slug: open-google-cloud-run-projects-api
- collection_type: open
  name: Google Cloud Run Admin Jobs Revisions API
  slug: open-google-cloud-run-revisions-api
- collection_type: open
  name: Google Cloud Run Admin API
  slug: open-google-cloud-run
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-run/rules/google-cloud-run-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-run-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-run/rules/google-cloud-run-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-run-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-run/vocabulary/google-cloud-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-run-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-run/data-model/google-cloud-run-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-run-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-run/cli/google-cloud-run-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-run-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-run/changelog/google-cloud-run-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-run-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-run/errors/google-cloud-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-run-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-run/conformance/google-cloud-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-run/llms/google-cloud-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-run-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-run/mcp/google-cloud-run-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-run-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-run/mcp/google-cloud-run-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-run-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-run/well-known/google-cloud-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-run/hosts/google-cloud-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-run-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-run/packages/google-cloud-run-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-run-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-run/packages/google-cloud-run-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-run-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S556671407:1794450193435011
- group: commercial
  href: https://artifacts.apis.io/google-cloud-run/plans/google-cloud-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-run-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-run/rate-limits/google-cloud-run-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-run-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-run/finops/google-cloud-run-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-run-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-run/capabilities/google-cloud-run-capability-edges.yml
  title: Google Cloud Run Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-run-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/run
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-run/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-run/agentic-access/google-cloud-run-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-run-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-run/security/google-cloud-run-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-run-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-run/security/google-cloud-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-run-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-run/authentication/google-cloud-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-run-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-run/scopes/google-cloud-run-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-run-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/run
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/run/docs/quickstarts
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.google.com/run/docs/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/run/docs/reference/rest
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/run/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/run/pricing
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
  url: https://cloud.google.com/run/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-run/json-ld/google-cloud-run-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-run-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-run/terms/google-cloud-run-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-run-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-run/eligibility/google-cloud-run-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-run-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-run/ai-preferences/google-cloud-run-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-run-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-run/data-license/google-cloud-run-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-run-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/cloud-run-mcp
created: '2026-03-13'
description: Google Cloud Run is a fully managed serverless platform that enables you to run stateless containers that are invocable via HTTP requests. It abstracts away infrastructure management so you can focus on building applications.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Run Finops
  primary_unit: vcpu-second
  service_category: ''
  slug: google-cloud-run-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-run.png
json_schemas:
- name: Google Cloud Run Service
  property_count: 15
  slug: google-cloud-run-service
jsonld:
- class_count: 17
  name: Google Cloud Run Context
  property_count: 2
  slug: google-cloud-run-context
layout: provider
mcp_servers:
- description: MCP server; 7 tools listed.
  name: Cloud Run MCP server
  slug: cloud-run-mcp-server
modified: '2026-05-19'
name: Google Cloud Run
nav: Providers
network: true
overview: 'Google Cloud Run is listed with 1 API on the [APIs.io](https://apis.io/) network: Projects API. Tagged areas include Cloud Run, Containers, Google Cloud, Serverless, and Platform-as-a-Service.


  The Google Cloud Run catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Run''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, API reference, and 41 more developer resources.'
plans:
- name: Google Cloud Run Plans Pricing
  plan_count: 13
  slug: google-cloud-run-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Google Cloud Run Rate Limits
  slug: google-cloud-run-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Run — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-run-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Run API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: google-cloud-run-rules
scopes:
- name: Google Cloud Run Scopes
  scope_count: 2
  slug: google-cloud-run-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 73.2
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
    base: 69.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.19
  coverage:
    artifact_dirs: 42
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 84.2
    discoverability: 71.7
    operational_transparency: 61.9
  previous_composite: 73.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
screenshot: https://apis.io/screenshots/google-cloud-run/google-cloud-run-2026-06-20T182136.png
security:
- kind: authentication
  name: Google Cloud Run Authentication
  slug: google-cloud-run-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Run Domain Security
  slug: google-cloud-run-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Run Vulnerability Disclosure
  slug: google-cloud-run-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-run
tags:
- Cloud Run
- Containers
- Google Cloud
- Serverless
- Platform-as-a-Service
website: https://cloud.google.com/run
---
