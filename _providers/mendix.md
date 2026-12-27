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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Mendix Agentic Access
  operation_count: 29
  slug: mendix-agentic-access
  summary_line: 29 operations · 15 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: REST API for managing app projects, branches, revisions, and build packages in Mendix Team Server. Uses Mendix API key authentication.
  name: Mendix Build API
  slug: build-api
- description: REST API for managing apps, members, and repository metadata in the Mendix platform. Uses PAT or Mendix API key authentication.
  name: Mendix App Repository API
  slug: app-repository-api
- baseURL: https://deploy.mendix.com/api/1
  baseurl_source: declared
  description: The Apps API from Mendix — 2 operation(s) for apps.
  name: Mendix Apps API
  phrasing_intents:
  - id: getApps
    intent: List apps on Mendix Cloud
    question: Which Mendix Cloud apps can I see?
  - id: postApps
    intent: Create a Free App
    question: How do I spin up a new Free App environment?
  - id: getAppsByAppId
    intent: Get an app's details
    question: What are the details of a specific app?
  - id: createEnvironment
    intent: Create an environment for an app
    question: How do I create a new environment with its own cluster and storage?
  - id: getEnvironments
    intent: List an app's environments
    question: What environments does an app have?
  - id: getEnvironment
    intent: Get an environment's status
    question: Is my environment up and what is its status?
  - id: deleteEnvironment
    intent: Delete an environment
    question: How do I delete an environment I no longer need?
  - id: updateConfigurations
    intent: Update an environment's settings
    question: How do I change an environment's display name or replicas?
  phrasing_ops: 12
  slug: mendix-apps-api
- baseURL: https://deploy.mendix.com/api/1
  baseurl_source: declared
  description: The Environments API from Mendix — 8 operation(s) for environments.
  name: Mendix Environments API
  phrasing_intents:
  - id: getAppsByAppIdEnvironments
    intent: List an app's environments
    question: Which environments does my Mendix app have?
  - id: getAppsByAppIdEnvironmentsByMode
    intent: Get an environment's details
    question: What is the state of my staging environment?
  - id: postAppsByAppIdEnvironmentsByModeStart
    intent: Start an environment
    question: How do I start a stopped staging environment?
  - id: getAppsByAppIdEnvironmentsByModeStartByJobId
    intent: Check an environment start job
    question: Did my environment start job succeed?
  - id: postAppsByAppIdEnvironmentsByModeStop
    intent: Stop an environment
    question: How do I stop a staging environment?
  - id: postAppsByAppIdEnvironmentsByModeClean
    intent: Clean an environment's data
    question: How do I wipe all data from a staging environment?
  - id: getAppsByAppIdEnvironmentsByModeSettings
    intent: Get an environment's settings
    question: What settings are configured on my staging environment?
  - id: postAppsByAppIdEnvironmentsByModeSettings
    intent: Update an environment's settings
    question: How do I change the settings of a staging environment?
  phrasing_ops: 9
  slug: mendix-environments-api
- baseURL: https://deploy.mendix.com/api/1
  baseurl_source: declared
  description: The Logs API from Mendix — 2 operation(s) for logs.
  name: Mendix Logs API
  phrasing_intents:
  - id: getAppsByAppIdEnvironmentsByModeLogsByDate
    intent: Download app logs for a date
    question: How do I download the app logs for a specific day?
  - id: getAppsByAppIdEnvironmentsByModeAccessLogsByDate
    intent: Download access logs for one date
    question: Can I download the access logs for a single day?
  phrasing_ops: 2
  slug: mendix-logs-api
- baseURL: https://deploy.mendix.com/api/1
  baseurl_source: declared
  description: The Packages API from Mendix — 3 operation(s) for packages.
  name: Mendix Packages API
  phrasing_intents:
  - id: getAppsByAppIdEnvironmentsByModePackage
    intent: Get the deployed package of an app environment
    question: Which package is currently deployed to my app's production environment?
  - id: postAppsByAppIdPackagesUpload
    intent: Upload a deployment package
    question: How do I upload a new deployment package for my app?
  - id: postAppsByAppIdEnvironmentsByModeTransport
    intent: Transport a package to an environment
    question: How do I move a package from staging to production?
  phrasing_ops: 3
  slug: mendix-packages-api
- baseURL: https://deploy.mendix.com/api/1
  baseurl_source: declared
  description: The Tags API from Mendix — 1 operation(s) for tags.
  name: Mendix Tags API
  phrasing_intents:
  - id: getAppsByAppIdEnvironmentsByModeTags
    intent: List tags on an app environment
    question: What tags are applied to my production environment?
  - id: postAppsByAppIdEnvironmentsByModeTags
    intent: Add tags to an app environment
    question: How do I tag a production environment?
  - id: deleteAppsByAppIdEnvironmentsByModeTags
    intent: Remove tags from an app environment
    question: How do I remove tags from an environment?
  phrasing_ops: 3
  slug: mendix-tags-api
artifact_total: 30
collections:
- collection_type: open
  name: Mendix Deploy API v1 Apps API
  slug: open-mendix-apps-api
- collection_type: open
  name: Mendix Deploy API v1 Apps Environments API
  slug: open-mendix-environments-api
- collection_type: open
  name: Mendix Deploy API v1 Apps Logs API
  slug: open-mendix-logs-api
- collection_type: open
  name: Mendix Deploy API v1 Apps Packages API
  slug: open-mendix-packages-api
- collection_type: open
  name: Mendix Deploy API v1 Apps Tags API
  slug: open-mendix-tags-api
- collection_type: open
  name: Mendix Deploy API v1
  slug: open-mendix
common:
- group: auth
  href: https://artifacts.apis.io/mendix/well-known/mendix-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mendix-status-security.txt
- group: commercial
  href: https://artifacts.apis.io/mendix/plans/mendix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mendix-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mendix/rules/mendix-rules.yml
  title: ''
  type: Spectral
  url: rules/mendix-rules.yml
- group: design
  href: https://artifacts.apis.io/mendix/json-ld/mendix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mendix-context.jsonld
- group: design
  href: https://artifacts.apis.io/mendix/vocabulary/mendix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mendix-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mendix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mendix/data-model/mendix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mendix-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mendix.com/trust/
- group: design
  href: https://artifacts.apis.io/mendix/errors/mendix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mendix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mendix/conformance/mendix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mendix-conformance.yml
- group: other
  href: https://artifacts.apis.io/mendix/overlays/mendix-apps-api-overlay.yml
  title: ''
  type: Overlay
  url: overlays/mendix-apps-api-overlay.yml
- group: agent
  href: https://artifacts.apis.io/mendix/llms/mendix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mendix-llms.txt
- group: auth
  href: https://artifacts.apis.io/mendix/well-known/mendix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mendix-security.txt
- group: auth
  href: https://artifacts.apis.io/mendix/well-known/mendix-mendix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mendix-mendix-security.txt
- group: agent
  href: https://artifacts.apis.io/mendix/well-known/mendix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mendix-well-known.yml
- group: other
  href: https://artifacts.apis.io/mendix/hosts/mendix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mendix-hosts.yml
- group: other
  href: https://artifacts.apis.io/mendix/vendors/mendix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mendix-vendors.yml
- group: build
  href: https://artifacts.apis.io/mendix/packages/mendix-packages.yml
  title: ''
  type: SDKs
  url: packages/mendix-packages.yml
- group: build
  href: https://artifacts.apis.io/mendix/packages/mendix-packages.yml
  title: ''
  type: Packages
  url: packages/mendix-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.mendix.com/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mendix.com/legal/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.mendix.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mendix.com/
- group: start
  title: ''
  type: SignUp
  url: https://signup.mendix.com/link/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mendix.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mendix.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mendix.com/releases/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mendix.com/apidocs-mxsdk/apidocs/deploy-api
- group: agent
  href: https://artifacts.apis.io/mendix/agentic-access/mendix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mendix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mendix/security/mendix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mendix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mendix/security/mendix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mendix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mendix/authentication/mendix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mendix-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mendix
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mendix
- group: company
  title: ''
  type: Website
  url: https://www.mendix.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mendix.com/apidocs-mxsdk/apidocs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mendix.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://signup.mendix.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://mendix.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.mendix.com/feed/
- group: other
  href: https://artifacts.apis.io/mendix/capabilities/mendix-capability-edges.yml
  title: Mendix Business Capability Map
  type: CapabilityMap
  url: capabilities/mendix-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mendix/terms/mendix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mendix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mendix/privacy/mendix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mendix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mendix/compliance/mendix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mendix-compliance.yml
- group: other
  href: https://artifacts.apis.io/mendix/eligibility/mendix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mendix-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mendix/data-license/mendix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mendix-data-license.yml
created: '2026-05-11'
description: Mendix, a Siemens company, is an enterprise low-code application development platform for designing, building, deploying, and operating multi-experience applications across web, mobile, and conversational interfaces. The platform spans Studio Pro modeling, the Mendix Cloud and private cloud runtimes, and governance and operational tooling for the full application lifecycle. Mendix exposes a suite of platform APIs (Deploy, Build, App Repository, User Management, Content, Studio Pro, and Apps APIs) secured by API keys or personal access tokens (PATs).
finops:
- has_sources: true
  method: derived
  name: Mendix Finops
  primary_unit: subscription
  service_category: ''
  slug: mendix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mendix.png
json_schemas:
- name: ConfigurationDeleteRequest
  property_count: 5
  slug: mendix-configuration-delete-request
- name: ConfigurationPatchRequest
  property_count: 20
  slug: mendix-configuration-patch-request
- name: EnvironmentCreateRequest
  property_count: 10
  slug: mendix-environment-create-request
jsonld:
- class_count: 7
  name: Mendix Context
  property_count: 60
  slug: mendix-context
layout: provider
modified: '2026-05-11'
name: Mendix
nav: Providers
network: true
overview: 'Mendix publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Apps API, Environments API, Logs API, and 4 more. Tagged areas include Low-Code, Application Development, Enterprise Platform, Application Lifecycle, and Deployment.


  The Mendix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mendix''s developer surface includes support, signup flow, changelog, API reference, authentication, documentation, pricing, and 39 more developer resources.'
plans:
- name: Mendix Plans Pricing
  plan_count: 4
  slug: mendix-plans-pricing
- name: Mendix Price Estimates
  plan_count: 0
  slug: mendix-price-estimates
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Mendix API Rules
  rule_count: 13
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 0
  slug: mendix-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.51
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.0
    catalog_earned_first_party: 12.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 19.7
    contract_quality: 61.1
    developer_ergonomics: 43.6
    discoverability: 85.7
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mendix/mendix-2026-06-20T185144.png
security:
- kind: authentication
  name: Mendix Authentication
  slug: mendix-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Mendix Domain Security
  slug: mendix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mendix Vulnerability Disclosure
  slug: mendix-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: mendix-create-and-retrieve-app
  slug: mendix-create-and-retrieve-app
  url: https://artifacts.apis.io/mendix/skills/mendix-create-and-retrieve-app.md
- name: mendix-deploy-package
  slug: mendix-deploy-package
  url: https://artifacts.apis.io/mendix/skills/mendix-deploy-package.md
- name: mendix-deploy-to-environment
  slug: mendix-deploy-to-environment
  url: https://artifacts.apis.io/mendix/skills/mendix-deploy-to-environment.md
- name: mendix-manage-tags
  slug: mendix-manage-tags
  url: https://artifacts.apis.io/mendix/skills/mendix-manage-tags.md
- name: mendix-start-environment
  slug: mendix-start-environment
  url: https://artifacts.apis.io/mendix/skills/mendix-start-environment.md
slug: mendix
tags:
- Low-Code
- Application Development
- Enterprise Platform
- Application Lifecycle
- Deployment
- Governance
website: https://www.mendix.com
---
