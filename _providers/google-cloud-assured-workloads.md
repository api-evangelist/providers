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
    agent_skills: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Google Cloud Assured Workloads Agentic Access
  operation_count: 17
  slug: google-cloud-assured-workloads-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 1
apis:
- baseURL: https://assuredworkloads.googleapis.com
  baseurl_source: declared
  description: The Cloud Assured Workloads Organizations API from Google Cloud Assured Workloads — 14 operation(s) for cloud assured workloads organizations.
  name: Google Cloud Assured Workloads Cloud Assured Workloads Organizations API
  phrasing_intents:
  - id: assuredworkloads.organizations.locations.workloads.enableResourceMonitoring
    intent: Enable resource violation monitoring
    question: How do I turn on resource violation monitoring for an Assured Workload?
  - id: assuredworkloads.organizations.locations.workloads.create
    intent: Create an Assured Workload
    question: How do I create a new Assured Workload for a compliance regime?
  - id: assuredworkloads.organizations.locations.workloads.list
    intent: List Assured Workloads
    question: Which Assured Workloads exist under a given CRM node?
  - id: assuredworkloads.organizations.locations.workloads.delete
    intent: Delete an Assured Workload
    question: How do I delete an Assured Workload?
  - id: assuredworkloads.organizations.locations.workloads.get
    intent: Get an Assured Workload
    question: What compliance regime and status does a given Assured Workload have?
  - id: assuredworkloads.organizations.locations.workloads.patch
    intent: Update an Assured Workload
    question: Can I rename an existing Assured Workload or change its labels?
  - id: assuredworkloads.organizations.locations.workloads.restrictAllowedResources
    intent: Restrict allowed resources in a workload
    question: How do I limit which GCP products can be used in an Assured Workload?
  - id: assuredworkloads.organizations.locations.workloads.enableComplianceUpdates
    intent: Enable compliance updates for a workload
    question: How do I get compliance updates for an Assured Workload?
  phrasing_ops: 17
  slug: google-cloud-assured-workloads-organizations-api
artifact_total: 25
collections:
- collection_type: postman
  name: Google Cloud Assured Workloads Violations API
  slug: postman-google-cloud-assured-workloads-violations-api
- collection_type: postman
  name: Google Cloud Assured Violations Workloads API
  slug: postman-google-cloud-assured-workloads-workloads-api
- collection_type: open
  name: Google Cloud Assured Workloads API
  slug: open-assured-workloads-api
- collection_type: open
  name: Google Cloud Assured Workloads Violations API
  slug: open-google-cloud-assured-workloads-violations-api
- collection_type: open
  name: Google Cloud Assured Violations Workloads API
  slug: open-google-cloud-assured-workloads-workloads-api
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-assured-workloads/rules/google-cloud-assured-workloads-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-assured-workloads-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-assured-workloads/rules/google-cloud-assured-workloads-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-assured-workloads-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-assured-workloads/vocabulary/google-cloud-assured-workloads-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-assured-workloads-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-assured-workloads/data-model/google-cloud-assured-workloads-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-assured-workloads-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-assured-workloads/cli/google-cloud-assured-workloads-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-assured-workloads-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-assured-workloads/changelog/google-cloud-assured-workloads-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-assured-workloads-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-assured-workloads/errors/google-cloud-assured-workloads-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-assured-workloads-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-assured-workloads/conformance/google-cloud-assured-workloads-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-assured-workloads-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-assured-workloads/llms/google-cloud-assured-workloads-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-assured-workloads-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-assured-workloads/well-known/google-cloud-assured-workloads-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-assured-workloads-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-assured-workloads/well-known/google-cloud-assured-workloads-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-assured-workloads-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-assured-workloads/hosts/google-cloud-assured-workloads-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-assured-workloads-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-assured-workloads/packages/google-cloud-assured-workloads-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-assured-workloads-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-assured-workloads/packages/google-cloud-assured-workloads-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-assured-workloads-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S639346758:1794455793682329
- group: commercial
  href: https://artifacts.apis.io/google-cloud-assured-workloads/plans/google-cloud-assured-workloads-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-assured-workloads-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-assured-workloads/rate-limits/google-cloud-assured-workloads-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-assured-workloads-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-assured-workloads/finops/google-cloud-assured-workloads-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-assured-workloads-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-cloud-assured-workloads/capabilities/google-cloud-assured-workloads-capability-edges.yml
  title: Google Cloud Assured Workloads Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-assured-workloads-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-assured-workloads/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-assured-workloads/agentic-access/google-cloud-assured-workloads-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-assured-workloads-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-assured-workloads/security/google-cloud-assured-workloads-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-assured-workloads-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-assured-workloads/security/google-cloud-assured-workloads-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-assured-workloads-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-assured-workloads/authentication/google-cloud-assured-workloads-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-assured-workloads-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-assured-workloads/scopes/google-cloud-assured-workloads-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-assured-workloads-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/assured-workloads
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/assured-workloads/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/assured-workloads/docs/reference/rest#authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/assured-workloads/pricing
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
  url: https://status.cloud.google.com
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/assured-workloads/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-assured-workloads/json-ld/google-cloud-assured-workloads-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-assured-workloads-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/assuredworkloads-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-assured-workloads/terms/google-cloud-assured-workloads-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-assured-workloads-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-assured-workloads/eligibility/google-cloud-assured-workloads-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-assured-workloads-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-assured-workloads/ai-preferences/google-cloud-assured-workloads-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-assured-workloads-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-assured-workloads/data-license/google-cloud-assured-workloads-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-assured-workloads-data-license.yml
created: '2026-03-13'
description: Google Cloud Assured Workloads enables organizations to create and manage compliance-controlled environments on Google Cloud. It provides guardrails for regulatory compliance frameworks such as FedRAMP, HIPAA, CJIS, ITAR, and others by enforcing organizational policies, data residency requirements, and access controls on cloud resources within designated workload environments.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Assured Workloads Finops
  primary_unit: of google cloud service usage expenditure within the folder
  service_category: ''
  slug: google-cloud-assured-workloads-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-assured-workloads.png
json_schemas:
- name: GoogleCloudAssuredworkloadsV1AcknowledgeViolationRequest
  property_count: 4
  slug: google-cloud-assured-workloads-google-cloud-assuredworkloads-v1-acknowledge-violation-request
- name: GoogleCloudAssuredworkloadsV1ListViolationsResponse
  property_count: 3
  slug: google-cloud-assured-workloads-google-cloud-assuredworkloads-v1-list-violations-response
- name: GoogleCloudAssuredworkloadsV1Violation
  property_count: 23
  slug: google-cloud-assured-workloads-google-cloud-assuredworkloads-v1-violation
- name: GoogleCloudAssuredworkloadsV1Workload
  property_count: 23
  slug: google-cloud-assured-workloads-google-cloud-assuredworkloads-v1-workload
- name: GoogleLongrunningListOperationsResponse
  property_count: 3
  slug: google-cloud-assured-workloads-google-longrunning-list-operations-response
- name: GoogleLongrunningOperation
  property_count: 5
  slug: google-cloud-assured-workloads-google-longrunning-operation
- name: Google Cloud Assured Workloads Workload
  property_count: 9
  slug: google-cloud-assured-workloads-workload
jsonld:
- class_count: 0
  name: Google Cloud Assured Workloads Context
  property_count: 2
  slug: google-cloud-assured-workloads-context
layout: provider
modified: '2026-09-16'
name: Google Cloud Assured Workloads
nav: Providers
network: true
overview: 'Google Cloud Assured Workloads is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud Assured Workloads Organizations API. Tagged areas include Compliance, Data Residency, FedRAMP, Governance, and HIPAA.


  The Google Cloud Assured Workloads catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Assured Workloads'' developer surface includes CLI, changelog, sandbox, authentication, developer portal, documentation, pricing, and 37 more developer resources.'
plans:
- name: Google Cloud Assured Workloads Plans Pricing
  plan_count: 3
  slug: google-cloud-assured-workloads-plans-pricing
- name: Google Cloud Assured Workloads Price Estimates
  plan_count: 0
  slug: google-cloud-assured-workloads-price-estimates
random_paper: 8
rate_limits:
- limit_count: 5
  name: Google Cloud Assured Workloads Rate Limits
  slug: google-cloud-assured-workloads-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Assured Workloads — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-assured-workloads-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Cloud Assured Workloads API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: google-cloud-assured-workloads-rules
scopes:
- name: Google Cloud Assured Workloads Scopes
  scope_count: 1
  slug: google-cloud-assured-workloads-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 71.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 65.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.84
  coverage:
    artifact_dirs: 43
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 64.7
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 71.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    score: 27.8
screenshot: https://apis.io/screenshots/google-cloud-assured-workloads/google-cloud-assured-workloads-2026-06-20T182042.png
security:
- kind: authentication
  name: Google Cloud Assured Workloads Authentication
  slug: google-cloud-assured-workloads-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Assured Workloads Domain Security
  slug: google-cloud-assured-workloads-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Assured Workloads Vulnerability Disclosure
  slug: google-cloud-assured-workloads-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-assured-workloads
tags:
- Compliance
- Data Residency
- FedRAMP
- Governance
- HIPAA
- Regulatory
website: https://www.google.com/
---
