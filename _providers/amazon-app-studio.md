---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Amazon App Studio Agentic Access
  operation_count: 2
  slug: amazon-app-studio-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL_template: https://appstudio.{region}.amazonaws.com
  baseurl_source: spec_template
  description: The Apps API from Amazon App Studio, for apps.
  name: Amazon App Studio Apps API
  phrasing_intents:
  - id: ListApps
    intent: List App Studio applications
    question: Which low-code applications have I built in App Studio?
  - id: GetApp
    intent: Get an App Studio application
    question: How do I see the details of one App Studio application?
  phrasing_ops: 2
  slug: amazon-app-studio-apps-api
artifact_total: 22
collections:
- collection_type: open
  name: Amazon App Studio Apps API
  slug: open-amazon-app-studio-apps-api
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AmazonAppDev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: commercial
  href: https://artifacts.apis.io/amazon-app-studio/finops/amazon-app-studio-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-app-studio-finops.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: auth
  href: https://artifacts.apis.io/amazon-app-studio/security/amazon-app-studio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-app-studio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-app-studio/security/amazon-app-studio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-app-studio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-app-studio/security/amazon-app-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-app-studio-domain-security.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/amazon-app-studio/lifecycle/amazon-app-studio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-app-studio-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/amazon-app-studio/llms/amazon-app-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-app-studio-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-app-studio/well-known/amazon-app-studio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-app-studio-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-app-studio/well-known/amazon-app-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-app-studio-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-app-studio/hosts/amazon-app-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-app-studio-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-app-studio/vendors/amazon-app-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-app-studio-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://aws.amazon.com/trust-center/?nc2=h_dsc_aa_trc
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/amazon-app-studio/plans/amazon-app-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-app-studio-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/app-studio/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/appstudio/latest/userguide/welcome.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/app-studio/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/app-studio/faqs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aws.amazon.com/appstudio/latest/userguide/doc-history.md
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.aws.amazon.com/appstudio/latest/userguide/quotas.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.aws.amazon.com/appstudio/latest/userguide/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
coverage:
  checked: '2026-11-11'
  detail: AWS publishes no API, SDK client or Smithy model for App Studio (absent from aws/api-models-aws; the prior OpenAPI for appstudio.amazonaws.com was a fabrication and was removed) - the service is console-only.
  evidence:
  - status: 200
    url: https://docs.aws.amazon.com/appstudio/latest/userguide/welcome.html
  - status: 404
    url: https://docs.aws.amazon.com/app-studio/latest/APIReference/Welcome.html
  - status: 404
    url: https://docs.aws.amazon.com/cli/latest/reference/appstudio/index.html
  reason: no-developer-program
  state: none
created: '2026-03-16'
description: Amazon App Studio (AWS App Studio) is a generative AI-powered low-code service from Amazon Web Services that lets technical business users build and deploy secure internal business applications from natural-language prompts, connecting them to AWS data sources and third-party APIs through connectors. It is operated through the App Studio console; AWS publishes no public API, SDK client or Smithy model for the service itself.
examples:
- key_count: 6
  name: Amazon App Studio App Example
  slug: amazon-app-studio-app-example
- key_count: 4
  name: Amazon App Studio Appsummary Example
  slug: amazon-app-studio-appsummary-example
- key_count: 2
  name: Amazon App Studio Listappsresponse Example
  slug: amazon-app-studio-listappsresponse-example
finops:
- has_sources: true
  method: derived
  name: Amazon App Studio Finops
  primary_unit: user hour
  service_category: ''
  slug: amazon-app-studio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-app-studio.png
json_schemas:
- name: App
  property_count: 6
  slug: amazon-app-studio-app
- name: AppSummary
  property_count: 4
  slug: amazon-app-studio-appsummary
- name: ListAppsResponse
  property_count: 2
  slug: amazon-app-studio-listappsresponse
json_structures:
- name: Amazon App Studio App Structure
  property_count: 0
  slug: amazon-app-studio-app-structure
- name: Amazon App Studio Appsummary Structure
  property_count: 0
  slug: amazon-app-studio-appsummary-structure
- name: Amazon App Studio Listappsresponse Structure
  property_count: 0
  slug: amazon-app-studio-listappsresponse-structure
jsonld:
- class_count: 0
  name: Amazon App Studio Context
  property_count: 6
  slug: amazon-app-studio-context
layout: provider
modified: '2026-11-11'
name: Amazon App Studio
nav: Providers
network: true
overview: 'Amazon App Studio publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Apps API. Tagged areas include Amazon Web Services, Application Development, Generative AI, Internal Tools, and Low-Code.


  The Amazon App Studio catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Amazon App Studio''s developer surface includes getting-started guide, sandbox, support, signup flow, documentation, pricing, FAQ, and 24 more developer resources.'
plans:
- name: Amazon App Studio Plans Pricing
  plan_count: 2
  slug: amazon-app-studio-plans-pricing
- name: Amazon App Studio Price Estimates
  plan_count: 0
  slug: amazon-app-studio-price-estimates
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon App Studio — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-app-studio-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Amazon App Studio API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 4
  slug: amazon-app-studio-spectral-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.67
      facet: regulatory
      mean: 17.9
      score: 29.0
      weight: 0.15
    base: 47.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.9
  coverage:
    artifact_dirs: 33
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 43.7
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 42.9
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/amazon-app-studio/amazon-app-studio-2026-07-25T195916.png
security:
- kind: authentication
  name: Amazon App Studio Authentication
  slug: amazon-app-studio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Amazon App Studio Domain Security
  slug: amazon-app-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon App Studio Vulnerability Disclosure
  slug: amazon-app-studio-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon App Studio Trust Center
  slug: amazon-app-studio-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-app-studio
tags:
- Amazon Web Services
- Application Development
- Generative AI
- Internal Tools
- Low-Code
- No-Code
website: https://aws.amazon.com/app-studio/
---
