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
    operation_distinctiveness: false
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 2
  name: Google Cloud Secret Manager Agentic Access
  operation_count: 58
  slug: google-cloud-secret-manager-agentic-access
  summary_line: 58 operations · 34 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://parametermanager.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Secret Manager — 40 operation(s) for projects.
  name: Google Cloud Secret Manager Projects API
  phrasing_intents:
  - id: parametermanager.projects.locations.list
    intent: List supported locations for a project
    question: Which Google Cloud regions can I store parameters in for my project?
  - id: parametermanager.projects.locations.get
    intent: Get details of one location
    question: What details are available about a single Google Cloud location?
  - id: parametermanager.projects.locations.templates.get
    intent: Get a parameter template
    question: How can I look up the details of a single parameter template?
  - id: parametermanager.projects.locations.templates.delete
    intent: Delete a parameter template
    question: Is it possible to permanently remove a parameter template?
  - id: parametermanager.projects.locations.templates.patch
    intent: Update a parameter template
    question: Can I change the labels or format on an existing parameter template?
  - id: parametermanager.projects.locations.templates.list
    intent: List parameter templates in a location
    question: Which parameter templates exist in my project and region?
  - id: parametermanager.projects.locations.templates.create
    intent: Create a parameter template
    question: How do I set up a new parameter template in a region?
  - id: parametermanager.projects.locations.templates.versions.list
    intent: List versions of a parameter template
    question: How can I see every version of a parameter template?
  phrasing_ops: 58
  slug: google-cloud-secret-manager-projects-api
artifact_total: 28
collections:
- collection_type: postman
  name: Google Cloud Secret Manager Secret Versions API
  slug: postman-google-cloud-secret-manager-secret-versions-api
- collection_type: postman
  name: Google Cloud Secret Manager Secret Versions Secrets API
  slug: postman-google-cloud-secret-manager-secrets-api
- collection_type: open
  name: Google Cloud Secret Manager Secret Versions API
  slug: open-google-cloud-secret-manager-secret-versions-api
- collection_type: open
  name: Google Cloud Secret Manager Secret Versions Secrets API
  slug: open-google-cloud-secret-manager-secrets-api
- collection_type: open
  name: Google Cloud Secret Manager API
  slug: open-openapi
common:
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1580488676:1794450195689953
- group: design
  href: https://artifacts.apis.io/google-cloud-secret-manager/rules/google-cloud-secret-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-secret-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-secret-manager/rules/google-cloud-secret-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-secret-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-secret-manager/json-ld/google-cloud-secret-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-secret-manager-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-secret-manager/vocabulary/google-cloud-secret-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-secret-manager-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-secret-manager/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-secret-manager/data-model/google-cloud-secret-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-secret-manager-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-secret-manager/cli/google-cloud-secret-manager-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-secret-manager-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-secret-manager/changelog/google-cloud-secret-manager-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-secret-manager-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-secret-manager/conventions/google-cloud-secret-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-secret-manager-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-secret-manager/lifecycle/google-cloud-secret-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-secret-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-secret-manager/errors/google-cloud-secret-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-secret-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-secret-manager/conformance/google-cloud-secret-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-secret-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-secret-manager/llms/google-cloud-secret-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-secret-manager-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-secret-manager/well-known/google-cloud-secret-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-secret-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-secret-manager/well-known/google-cloud-secret-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-secret-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-secret-manager/hosts/google-cloud-secret-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-secret-manager-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-secret-manager/packages/google-cloud-secret-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-secret-manager-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-secret-manager/packages/google-cloud-secret-manager-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-secret-manager-packages.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-secret-manager/plans/google-cloud-secret-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-secret-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-secret-manager/rate-limits/google-cloud-secret-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-secret-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-secret-manager/finops/google-cloud-secret-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-secret-manager-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-cloud-secret-manager/capabilities/google-cloud-secret-manager-capability-edges.yml
  title: Google Cloud Secret Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-secret-manager-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-secret-manager/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-secret-manager/agentic-access/google-cloud-secret-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-secret-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-secret-manager/security/google-cloud-secret-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-secret-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-secret-manager/security/google-cloud-secret-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-secret-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-secret-manager/authentication/google-cloud-secret-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-secret-manager-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-secret-manager/scopes/google-cloud-secret-manager-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-secret-manager-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/secret-manager
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/secret-manager/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/secret-manager/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/secret-manager/pricing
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
  url: https://cloud.google.com/secret-manager/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-secret-manager/json-ld/context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/feeds/secret-manager-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-secret-manager/terms/google-cloud-secret-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-secret-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-secret-manager/eligibility/google-cloud-secret-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-secret-manager-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-secret-manager/data-license/google-cloud-secret-manager-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-secret-manager-data-license.yml
created: '2026-03-13'
description: Google Cloud Secret Manager is a secure and convenient storage system for API keys, passwords, certificates, and other sensitive data. It provides a central place to manage, access, and audit secrets across Google Cloud with automatic versioning, IAM-based access control, and audit logging.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Secret Manager Finops
  primary_unit: active secret version per hour
  service_category: ''
  slug: google-cloud-secret-manager-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-secret-manager.png
json_schemas:
- name: Location
  property_count: 5
  slug: google-cloud-secret-manager-location
- name: Parameter
  property_count: 8
  slug: google-cloud-secret-manager-parameter
- name: ParameterVersion
  property_count: 7
  slug: google-cloud-secret-manager-parameter-version
- name: RenderTemplateVersionResponse
  property_count: 5
  slug: google-cloud-secret-manager-render-template-version-response
- name: SecretVersion
  property_count: 7
  slug: google-cloud-secret-manager-secret-version
- name: Template
  property_count: 5
  slug: google-cloud-secret-manager-template
- name: TemplateVersion
  property_count: 5
  slug: google-cloud-secret-manager-template-version
- name: Secret
  property_count: 10
  slug: secret
jsonld:
- class_count: 2
  name: context Context
  property_count: 0
  slug: context
- class_count: 50
  name: Google Cloud Secret Manager Context
  property_count: 82
  slug: google-cloud-secret-manager-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Secret Manager
nav: Providers
network: true
overview: 'Google Cloud Secret Manager publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Projects API. Tagged areas include Configuration, Credentials, Google Cloud, Key Management, and Secrets.


  The Google Cloud Secret Manager catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Secret Manager''s developer surface includes sandbox, CLI, changelog, authentication, developer portal, getting-started guide, documentation, and 41 more developer resources.'
plans:
- name: Google Cloud Secret Manager Plans Pricing
  plan_count: 6
  slug: google-cloud-secret-manager-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 7
  name: Google Cloud Secret Manager Rate Limits
  slug: google-cloud-secret-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Secret Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-secret-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Cloud Secret Manager API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-secret-manager-rules
scopes:
- name: Google Cloud Secret Manager Scopes
  scope_count: 1
  slug: google-cloud-secret-manager-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 74.3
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
    base: 71.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.28
  coverage:
    artifact_dirs: 45
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 78.0
    discoverability: 83.9
    operational_transparency: 71.4
  previous_composite: 74.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
screenshot: https://apis.io/screenshots/google-cloud-secret-manager/google-cloud-secret-manager-2026-08-17T082610.png
security:
- kind: authentication
  name: Google Cloud Secret Manager Authentication
  slug: google-cloud-secret-manager-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Secret Manager Domain Security
  slug: google-cloud-secret-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Secret Manager Vulnerability Disclosure
  slug: google-cloud-secret-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: rotate-secret-version
  slug: google-cloud-secret-manager-rotate-secret-version
  url: https://artifacts.apis.io/google-cloud-secret-manager/skills/google-cloud-secret-manager-rotate-secret-version.md
- name: store-and-access-secret
  slug: google-cloud-secret-manager-store-and-access-secret
  url: https://artifacts.apis.io/google-cloud-secret-manager/skills/google-cloud-secret-manager-store-and-access-secret.md
slug: google-cloud-secret-manager
tags:
- Configuration
- Credentials
- Google Cloud
- Key Management
- Secrets
- Security
website: https://www.google.com/
---
