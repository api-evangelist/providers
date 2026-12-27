---
access_model:
  confidence: medium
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
  trial: false
  try_now: false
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
- acting_count: 12
  human_in_the_loop: 0
  name: Google Cloud Binary Authorization Agentic Access
  operation_count: 21
  slug: google-cloud-binary-authorization-agentic-access
  summary_line: 21 operations · 12 acting
api_count: 2
apis:
- baseURL: https://binaryauthorization.googleapis.com
  baseurl_source: declared
  description: The Cloud Binary Authorization Projects API from Google Cloud Binary Authorization — 13 operation(s) for cloud binary authorization projects.
  name: Google Cloud Binary Authorization Cloud Binary Authorization Projects API
  phrasing_intents:
  - id: binaryauthorization.projects.getPolicy
    intent: Get the Binary Authorization policy for a project
    question: What does my project's Binary Authorization policy require for container images?
  - id: binaryauthorization.projects.updatePolicy
    intent: Set the Binary Authorization policy for a project
    question: How do I require all images in my project to be signed before deployment?
  - id: binaryauthorization.projects.attestors.delete
    intent: Delete an attestor
    question: How do I remove an attestor from my project?
  - id: binaryauthorization.projects.attestors.get
    intent: Get an attestor
    question: How do I look up one attestor in my project?
  - id: binaryauthorization.projects.attestors.update
    intent: Update an attestor
    question: How do I change the description of an attestor?
  - id: binaryauthorization.projects.attestors.testIamPermissions
    intent: Check IAM permissions on an attestor
    question: Which IAM permissions does my user have on an attestor?
  - id: binaryauthorization.projects.attestors.list
    intent: List attestors in a project
    question: Which attestors are configured in my project?
  - id: binaryauthorization.projects.attestors.create
    intent: Create an attestor
    question: How do I add a new attestor to my project?
  phrasing_ops: 20
  slug: google-cloud-binary-authorization-projects-api
- baseURL: https://binaryauthorization.googleapis.com
  baseurl_source: declared
  description: The Cloud Binary Authorization Systempolicy API from Google Cloud Binary Authorization — 1 operation(s) for cloud binary authorization systempolicy.
  name: Google Cloud Binary Authorization Cloud Binary Authorization Systempolicy API
  phrasing_intents:
  - id: binaryauthorization.systempolicy.getPolicy
    intent: Get the system policy
    question: What is the current system policy in my location?
  phrasing_ops: 1
  slug: google-cloud-binary-authorization-systempolicy-api
artifact_total: 26
collections:
- collection_type: postman
  name: Google Cloud Binary Authorization Attestations API
  slug: postman-google-cloud-binary-authorization-attestations-api
- collection_type: postman
  name: Google Cloud Binary Authorization Attestations Attestors API
  slug: postman-google-cloud-binary-authorization-attestors-api
- collection_type: postman
  name: Google Cloud Binary Authorization Attestations Policy API
  slug: postman-google-cloud-binary-authorization-policy-api
- collection_type: open
  name: Google Cloud Binary Authorization API
  slug: open-binary-authorization-api
- collection_type: open
  name: Google Cloud Binary Authorization Attestations API
  slug: open-google-cloud-binary-authorization-attestations-api
- collection_type: open
  name: Google Cloud Binary Authorization Attestations Attestors API
  slug: open-google-cloud-binary-authorization-attestors-api
- collection_type: open
  name: Google Cloud Binary Authorization Attestations Policy API
  slug: open-google-cloud-binary-authorization-policy-api
common:
- group: other
  href: https://artifacts.apis.io/google-cloud-binary-authorization/capabilities/google-cloud-binary-authorization-capability-edges.yml
  title: Google Cloud Binary Authorization Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-binary-authorization-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-binary-authorization/rules/google-cloud-binary-authorization-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-binary-authorization-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-binary-authorization/rules/google-cloud-binary-authorization-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-binary-authorization-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-binary-authorization/vocabulary/google-cloud-binary-authorization-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-binary-authorization-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-binary-authorization/data-model/google-cloud-binary-authorization-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-binary-authorization-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-binary-authorization/cli/google-cloud-binary-authorization-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-binary-authorization-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-binary-authorization/changelog/google-cloud-binary-authorization-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-binary-authorization-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-binary-authorization/errors/google-cloud-binary-authorization-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-binary-authorization-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-binary-authorization/conformance/google-cloud-binary-authorization-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-binary-authorization-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-binary-authorization/llms/google-cloud-binary-authorization-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-binary-authorization-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-binary-authorization/well-known/google-cloud-binary-authorization-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-binary-authorization-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-binary-authorization/well-known/google-cloud-binary-authorization-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-binary-authorization-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-binary-authorization/hosts/google-cloud-binary-authorization-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-binary-authorization-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-binary-authorization/packages/google-cloud-binary-authorization-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-binary-authorization-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-binary-authorization/packages/google-cloud-binary-authorization-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-binary-authorization-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S639346758:1794446612096360
- group: commercial
  href: https://artifacts.apis.io/google-cloud-binary-authorization/plans/google-cloud-binary-authorization-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-binary-authorization-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-binary-authorization/rate-limits/google-cloud-binary-authorization-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-binary-authorization-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-binary-authorization/finops/google-cloud-binary-authorization-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-binary-authorization-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-binary-authorization/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-binary-authorization/agentic-access/google-cloud-binary-authorization-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-binary-authorization-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-binary-authorization/security/google-cloud-binary-authorization-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-binary-authorization-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-binary-authorization/security/google-cloud-binary-authorization-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-binary-authorization-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-binary-authorization/authentication/google-cloud-binary-authorization-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-binary-authorization-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-binary-authorization/scopes/google-cloud-binary-authorization-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-binary-authorization-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/binary-authorization
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/binary-authorization/docs/getting-started-cli
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/binary-authorization/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/binary-authorization/docs/reference/rest#authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/binary-authorization/pricing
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
  url: https://cloud.google.com/binary-authorization/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-binary-authorization/json-ld/google-cloud-binary-authorization-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-binary-authorization-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/binary-authorization-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-binary-authorization/terms/google-cloud-binary-authorization-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-binary-authorization-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-binary-authorization/eligibility/google-cloud-binary-authorization-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-binary-authorization-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-binary-authorization/data-license/google-cloud-binary-authorization-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-binary-authorization-data-license.yml
created: '2026-03-13'
description: Google Cloud Binary Authorization is a deploy-time security control that ensures only trusted container images are deployed on Google Kubernetes Engine (GKE), Cloud Run, and Anthos clusters. It uses attestation-based policies to validate that container images have been signed by trusted authorities before allowing deployment, helping enforce software supply chain security.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Binary Authorization Finops
  primary_unit: cluster per hour
  service_category: ''
  slug: google-cloud-binary-authorization-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-binary-authorization.png
json_schemas:
- name: Attestor
  property_count: 5
  slug: google-cloud-binary-authorization-attestor
- name: IamPolicy
  property_count: 3
  slug: google-cloud-binary-authorization-iam-policy
- name: ListPlatformPoliciesResponse
  property_count: 2
  slug: google-cloud-binary-authorization-list-platform-policies-response
- name: PlatformPolicy
  property_count: 5
  slug: google-cloud-binary-authorization-platform-policy
- name: Google Cloud Binary Authorization Policy
  property_count: 8
  slug: google-cloud-binary-authorization-policy
- name: ValidateAttestationOccurrenceRequest
  property_count: 3
  slug: google-cloud-binary-authorization-validate-attestation-occurrence-request
jsonld:
- class_count: 0
  name: Google Cloud Binary Authorization Context
  property_count: 3
  slug: google-cloud-binary-authorization-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Binary Authorization
nav: Providers
network: true
overview: 'Google Cloud Binary Authorization is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Cloud Binary Authorization Projects API and Cloud Binary Authorization Systempolicy API. Tagged areas include Attestation, Container Security, DevSecOps, Kubernetes, and Policy Enforcement.


  The Google Cloud Binary Authorization catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Binary Authorization''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 37 more developer resources.'
plans:
- name: Google Cloud Binary Authorization Plans Pricing
  plan_count: 2
  slug: google-cloud-binary-authorization-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Google Cloud Binary Authorization Rate Limits
  slug: google-cloud-binary-authorization-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Binary Authorization — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-binary-authorization-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Cloud Binary Authorization API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 5
  slug: google-cloud-binary-authorization-rules
scopes:
- name: Google Cloud Binary Authorization Scopes
  scope_count: 1
  slug: google-cloud-binary-authorization-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 69.0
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
    base: 65.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.98
  coverage:
    artifact_dirs: 42
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 76.3
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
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
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-binary-authorization/google-cloud-binary-authorization-2026-06-20T182045.png
security:
- kind: authentication
  name: Google Cloud Binary Authorization Authentication
  slug: google-cloud-binary-authorization-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Binary Authorization Domain Security
  slug: google-cloud-binary-authorization-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Binary Authorization Vulnerability Disclosure
  slug: google-cloud-binary-authorization-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-binary-authorization
tags:
- Attestation
- Container Security
- DevSecOps
- Kubernetes
- Policy Enforcement
- Supply Chain Security
website: https://www.google.com/
---
