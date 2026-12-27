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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 2
  name: Google reCAPTCHA Agentic Access
  operation_count: 24
  slug: google-recaptcha-agentic-access
  summary_line: 24 operations · 13 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: The reCAPTCHA Site Verify API is the standard verification endpoint for reCAPTCHA v2 and v3 tokens. After a user completes a reCAPTCHA challenge on the frontend, the backend sends the response token t
  name: reCAPTCHA Site Verify API
  slug: recaptcha-site-verify-api
- baseURL: https://recaptchaenterprise.googleapis.com
  baseurl_source: declared
  description: The Recaptcha Projects API from Google reCAPTCHA — 17 operation(s) for recaptcha projects.
  name: Google reCAPTCHA Recaptcha Projects API
  phrasing_intents:
  - id: recaptchaenterprise.projects.firewallpolicies.create
    intent: Create a reCAPTCHA Enterprise firewall policy
    question: How do I block traffic to a specific path with reCAPTCHA Enterprise?
  - id: recaptchaenterprise.projects.firewallpolicies.list
    intent: List reCAPTCHA Enterprise firewall policies
    question: Which firewall policies are configured in my reCAPTCHA Enterprise project?
  - id: recaptchaenterprise.projects.firewallpolicies.patch
    intent: Update a reCAPTCHA Enterprise firewall policy
    question: Can I change the path or actions of an existing firewall policy?
  - id: recaptchaenterprise.projects.firewallpolicies.get
    intent: Get a reCAPTCHA Enterprise firewall policy
    question: What conditions does one of my firewall policies use?
  - id: recaptchaenterprise.projects.firewallpolicies.delete
    intent: Delete a reCAPTCHA Enterprise firewall policy
    question: How do I remove a firewall policy from my project?
  - id: recaptchaenterprise.projects.firewallpolicies.reorder
    intent: Reorder reCAPTCHA Enterprise firewall policies
    question: Can I change the order in which firewall policies are evaluated?
  - id: recaptchaenterprise.projects.assessments.annotate
    intent: Annotate a reCAPTCHA Enterprise assessment
    question: How do I mark a reCAPTCHA Enterprise assessment as fraudulent?
  - id: recaptchaenterprise.projects.assessments.create
    intent: Create a reCAPTCHA Enterprise assessment
    question: How do I assess whether a login attempt is legitimate?
  phrasing_ops: 24
  slug: google-recaptcha-projects-api
artifact_total: 26
collections:
- collection_type: postman
  name: Google reCAPTCHA reCAPTCHA Enterprise Assessments API
  slug: postman-google-recaptcha-assessments-api
- collection_type: postman
  name: Google reCAPTCHA reCAPTCHA Enterprise Assessments Keys API
  slug: postman-google-recaptcha-keys-api
- collection_type: open
  name: Google reCAPTCHA reCAPTCHA Enterprise Assessments API
  slug: open-google-recaptcha-assessments-api
- collection_type: open
  name: Google reCAPTCHA reCAPTCHA Enterprise Assessments Keys API
  slug: open-google-recaptcha-keys-api
- collection_type: open
  name: Google reCAPTCHA reCAPTCHA Enterprise API
  slug: open-recaptcha-enterprise
common:
- group: design
  href: https://artifacts.apis.io/google-recaptcha/rules/google-recaptcha-rules.yml
  title: ''
  type: Spectral
  url: rules/google-recaptcha-rules.yml
- group: design
  href: https://artifacts.apis.io/google-recaptcha/rules/google-recaptcha-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-recaptcha-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-recaptcha/vocabulary/google-recaptcha-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-recaptcha-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-recaptcha/data-model/google-recaptcha-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-recaptcha-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-recaptcha/changelog/google-recaptcha-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-recaptcha-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-recaptcha/conventions/google-recaptcha-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-recaptcha-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-recaptcha/lifecycle/google-recaptcha-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-recaptcha-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-recaptcha/errors/google-recaptcha-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-recaptcha-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-recaptcha/conformance/google-recaptcha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-recaptcha-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-recaptcha/llms/google-recaptcha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-recaptcha-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-recaptcha/well-known/google-recaptcha-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-recaptcha-www-security.txt
- group: agent
  href: https://artifacts.apis.io/google-recaptcha/well-known/google-recaptcha-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-recaptcha-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-recaptcha/hosts/google-recaptcha-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-recaptcha-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-recaptcha/integrations/google-recaptcha-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-recaptcha-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-recaptcha/packages/google-recaptcha-packages.yml
  title: ''
  type: Packages
  url: packages/google-recaptcha-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S556671407:1794453672364155
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-recaptcha/plans/google-recaptcha-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-recaptcha-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-recaptcha/rate-limits/google-recaptcha-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-recaptcha-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-recaptcha/finops/google-recaptcha-finops.yml
  title: ''
  type: FinOps
  url: finops/google-recaptcha-finops.yml
- group: other
  href: https://artifacts.apis.io/google-recaptcha/capabilities/google-recaptcha-capability-edges.yml
  title: Google reCAPTCHA Business Capability Map
  type: CapabilityMap
  url: capabilities/google-recaptcha-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/security/products/recaptcha
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-recaptcha/overview
- group: agent
  href: https://artifacts.apis.io/google-recaptcha/agentic-access/google-recaptcha-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-recaptcha-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-recaptcha/security/google-recaptcha-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-recaptcha-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-recaptcha/security/google-recaptcha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-recaptcha-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-recaptcha/authentication/google-recaptcha-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-recaptcha-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-recaptcha/scopes/google-recaptcha-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-recaptcha-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/recaptcha/docs/implementation-workflow
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/recaptcha-enterprise/pricing
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/recaptcha-enterprise/docs/authentication
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/security/recaptcha
- group: build
  title: ''
  type: SDKs
  url: https://cloud.google.com/recaptcha-enterprise/docs/libraries
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/recaptcha-enterprise/docs/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: design
  href: https://artifacts.apis.io/google-recaptcha/json-ld/google-recaptcha-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-recaptcha-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/recaptcha/docs/reference/rest
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/recaptcha/docs/release-notes
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/recaptcha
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
  type: SLA
  url: https://cloud.google.com/recaptcha/sla
created: '2026-03-13'
description: Google reCAPTCHA is a security service that protects websites and applications from spam and abuse by verifying that interactions are from real humans rather than bots, offering Enterprise and standard APIs for site verification and risk assessment.
finops:
- has_sources: true
  method: derived
  name: Google reCAPTCHA Finops
  primary_unit: assessments
  service_category: ''
  slug: google-recaptcha-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-recaptcha.png
json_schemas:
- name: reCAPTCHA Enterprise Assessment
  property_count: 4
  slug: google-recaptcha-assessment
- name: GoogleCloudRecaptchaenterpriseV1AnnotateAssessmentRequest
  property_count: 6
  slug: google-recaptcha-google-cloud-recaptchaenterprise-v1-annotate-assessment-request
- name: GoogleCloudRecaptchaenterpriseV1Assessment
  property_count: 13
  slug: google-recaptcha-google-cloud-recaptchaenterprise-v1-assessment
- name: GoogleCloudRecaptchaenterpriseV1FirewallPolicy
  property_count: 5
  slug: google-recaptcha-google-cloud-recaptchaenterprise-v1-firewall-policy
- name: GoogleCloudRecaptchaenterpriseV1Key
  property_count: 11
  slug: google-recaptcha-google-cloud-recaptchaenterprise-v1-key
- name: GoogleCloudRecaptchaenterpriseV1Metrics
  property_count: 4
  slug: google-recaptcha-google-cloud-recaptchaenterprise-v1-metrics
- name: GoogleCloudRecaptchaenterpriseV1SearchRelatedAccountGroupMembershipsRequest
  property_count: 4
  slug: google-recaptcha-google-cloud-recaptchaenterprise-v1-search-related-account-group-memberships-request
jsonld:
- class_count: 0
  name: Google Recaptcha Context
  property_count: 3
  slug: google-recaptcha-context
layout: provider
modified: '2026-05-19'
name: Google reCAPTCHA
nav: Providers
network: true
overview: 'Google reCAPTCHA is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Recaptcha Projects API, and 1 more. Tagged areas include Abuse Prevention, Bot Detection, CAPTCHA, Fraud Prevention, and Google Cloud.


  The Google reCAPTCHA catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google reCAPTCHA''s developer surface includes changelog, documentation, authentication, getting-started guide, pricing, developer console, support, and 38 more developer resources.'
plans:
- name: Google reCAPTCHA Plans Pricing
  plan_count: 3
  slug: google-recaptcha-plans-pricing
- name: Google reCAPTCHA Price Estimates
  plan_count: 0
  slug: google-recaptcha-price-estimates
random_paper: 21
rate_limits:
- limit_count: 6
  name: Google reCAPTCHA Rate Limits
  slug: google-recaptcha-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google reCAPTCHA — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-recaptcha-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google reCAPTCHA API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: google-recaptcha-rules
scopes:
- name: Google reCAPTCHA Scopes
  scope_count: 1
  slug: google-recaptcha-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 69.7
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
    base: 66.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.72
  coverage:
    artifact_dirs: 39
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 64.7
    discoverability: 83.9
    operational_transparency: 71.4
  previous_composite: 69.7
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
    score: 0.0
screenshot: https://apis.io/screenshots/google-recaptcha/google-recaptcha-2026-06-20T182229.png
security:
- kind: authentication
  name: Google reCAPTCHA Authentication
  slug: google-recaptcha-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google reCAPTCHA Domain Security
  slug: google-recaptcha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google reCAPTCHA Vulnerability Disclosure
  slug: google-recaptcha-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-recaptcha
tags:
- Abuse Prevention
- Bot Detection
- CAPTCHA
- Fraud Prevention
- Google Cloud
- Security
website: https://cloud.google.com/security/products/recaptcha
---
