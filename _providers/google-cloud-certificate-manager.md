---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dry_run_mode: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: Google Cloud Certificate Manager Agentic Access
  operation_count: 75
  slug: google-cloud-certificate-manager-agentic-access
  summary_line: 75 operations · 44 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://certificatemanager.googleapis.com/v1
  baseurl_source: declared
  description: Operations for managing certificate maps
  name: Google Cloud Certificate Manager Certificate Maps API
  slug: google-cloud-certificate-manager-certificatemaps-api
- baseURL: https://certificatemanager.googleapis.com/v1
  baseurl_source: declared
  description: Operations for managing TLS certificates
  name: Google Cloud Certificate Manager Certificates API
  slug: google-cloud-certificate-manager-certificates-api
- baseURL: https://certificatemanager.googleapis.com/v1
  baseurl_source: declared
  description: Operations for managing DNS authorizations
  name: Google Cloud Certificate Manager Dns Authorizations API
  slug: google-cloud-certificate-manager-dnsauthorizations-api
- baseURL: https://privateca.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Certificate Manager, for projects.
  name: Google Cloud Certificate Manager Projects API
  phrasing_intents:
  - id: privateca.projects.locations.get
    intent: Get a location
    question: What details are available for one location in Certificate Manager?
  - id: privateca.projects.locations.list
    intent: List locations
    question: Which locations support Certificate Manager?
  - id: privateca.projects.locations.caPools.patch
    intent: Update a private CA pool
    question: How do I change the tier of a private CA pool?
  - id: privateca.projects.locations.caPools.delete
    intent: Delete a private CA pool
    question: How do I delete a private CA pool?
  - id: privateca.projects.locations.caPools.get
    intent: Get a private CA pool
    question: What are the details of one private CA pool?
  - id: privateca.projects.locations.caPools.list
    intent: List private CA pools
    question: Which private CA pools exist in my project?
  - id: privateca.projects.locations.caPools.create
    intent: Create a private CA pool
    question: How do I create a private CA pool in Certificate Authority Manager?
  - id: privateca.projects.locations.caPools.getIamPolicy
    intent: Get the IAM policy on a CA pool
    question: Who has access to a private CA pool?
  phrasing_ops: 75
  slug: google-cloud-certificate-manager-projects-api
artifact_total: 34
collections:
- collection_type: postman
  name: Google Cloud Certificate Manager CertificateMaps API
  slug: postman-google-cloud-certificate-manager-certificatemaps-api
- collection_type: postman
  name: Google Cloud Certificate Manager CertificateMaps Certificates API
  slug: postman-google-cloud-certificate-manager-certificates-api
- collection_type: postman
  name: Google Cloud Certificate Manager CertificateMaps DnsAuthorizations API
  slug: postman-google-cloud-certificate-manager-dnsauthorizations-api
- collection_type: open
  name: Google Cloud Certificate Manager API
  slug: open-certificate-manager-api
- collection_type: open
  name: Google Cloud Certificate Manager CertificateMaps API
  slug: open-google-cloud-certificate-manager-certificatemaps-api
- collection_type: open
  name: Google Cloud Certificate Manager CertificateMaps Certificates API
  slug: open-google-cloud-certificate-manager-certificates-api
- collection_type: open
  name: Google Cloud Certificate Manager CertificateMaps DnsAuthorizations API
  slug: open-google-cloud-certificate-manager-dnsauthorizations-api
common:
- group: other
  href: https://artifacts.apis.io/google-cloud-certificate-manager/overlays/google-cloud-certificate-manager-projects-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-certificate-manager-projects-api-phrasing-overlay.yaml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: design
  href: https://artifacts.apis.io/google-cloud-certificate-manager/rules/google-cloud-certificate-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-certificate-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-certificate-manager/rules/google-cloud-certificate-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-certificate-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-certificate-manager/vocabulary/google-cloud-certificate-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-certificate-manager-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-certificate-manager/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-certificate-manager/data-model/google-cloud-certificate-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-certificate-manager-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-certificate-manager/cli/google-cloud-certificate-manager-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-certificate-manager-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-certificate-manager/changelog/google-cloud-certificate-manager-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-certificate-manager-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-certificate-manager/conventions/google-cloud-certificate-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-certificate-manager-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cloud.google.com/certificate-manager/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-cloud-certificate-manager/lifecycle/google-cloud-certificate-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-certificate-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-certificate-manager/errors/google-cloud-certificate-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-certificate-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-certificate-manager/conformance/google-cloud-certificate-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-certificate-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-certificate-manager/llms/google-cloud-certificate-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-certificate-manager-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-certificate-manager/well-known/google-cloud-certificate-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-certificate-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-certificate-manager/well-known/google-cloud-certificate-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-certificate-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-certificate-manager/hosts/google-cloud-certificate-manager-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/google-cloud-certificate-manager-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-certificate-manager/integrations/google-cloud-certificate-manager-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/google-cloud-certificate-manager-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-certificate-manager/packages/google-cloud-certificate-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-certificate-manager-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-certificate-manager/packages/google-cloud-certificate-manager-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-certificate-manager-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S524009570:1794446612596120
- group: commercial
  href: https://artifacts.apis.io/google-cloud-certificate-manager/plans/google-cloud-certificate-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-certificate-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-certificate-manager/rate-limits/google-cloud-certificate-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-certificate-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-certificate-manager/finops/google-cloud-certificate-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-certificate-manager-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-certificate-manager/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-certificate-manager/agentic-access/google-cloud-certificate-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-certificate-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-certificate-manager/security/google-cloud-certificate-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-certificate-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-certificate-manager/security/google-cloud-certificate-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-certificate-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-certificate-manager/authentication/google-cloud-certificate-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-certificate-manager-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-certificate-manager/scopes/google-cloud-certificate-manager-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-certificate-manager-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/certificate-manager
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/certificate-manager/docs/overview
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/certificate-manager/docs
- group: auth
  title: ''
  type: Authentication
  url: https://docs.cloud.google.com/certificate-manager/docs/apis
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/certificate-manager/pricing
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
  url: https://cloud.google.com/certificate-manager/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-certificate-manager/json-ld/google-cloud-certificate-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-certificate-manager-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-certificate-manager/terms/google-cloud-certificate-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-certificate-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-certificate-manager/eligibility/google-cloud-certificate-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-certificate-manager-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-certificate-manager/ai-preferences/google-cloud-certificate-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-certificate-manager-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-certificate-manager/data-license/google-cloud-certificate-manager-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-certificate-manager-data-license.yml
created: '2026-03-13'
description: Google Cloud Certificate Manager is a service that lets you acquire and manage TLS (SSL) certificates for use with Google Cloud load balancers and other Google Cloud services. It supports provisioning, renewing, and deploying both Google-managed and self-managed certificates, simplifying certificate lifecycle management at scale.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Certificate Manager Finops
  primary_unit: certificates/month
  service_category: ''
  slug: google-cloud-certificate-manager-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-certificate-manager.png
json_schemas:
- name: CertificateAuthority
  property_count: 20
  slug: google-cloud-certificate-manager-certificate-authority
- name: CertificateIssuanceConfig
  property_count: 10
  slug: google-cloud-certificate-manager-certificate-issuance-config
- name: CertificateMapEntry
  property_count: 9
  slug: google-cloud-certificate-manager-certificate-map-entry
- name: CertificateRevocationList
  property_count: 10
  slug: google-cloud-certificate-manager-certificate-revocation-list
- name: Google Cloud Certificate Manager Certificate
  property_count: 11
  slug: google-cloud-certificate-manager-certificate
- name: CertificateTemplate
  property_count: 9
  slug: google-cloud-certificate-manager-certificate-template
- name: DnsAuthorization
  property_count: 9
  slug: google-cloud-certificate-manager-dns-authorization
- name: ExternalAccountKey
  property_count: 3
  slug: google-cloud-certificate-manager-external-account-key
- name: Operation
  property_count: 5
  slug: google-cloud-certificate-manager-operation
- name: Policy
  property_count: 4
  slug: google-cloud-certificate-manager-policy
- name: TrustConfig
  property_count: 10
  slug: google-cloud-certificate-manager-trust-config
jsonld:
- class_count: 0
  name: Google Cloud Certificate Manager Context
  property_count: 3
  slug: google-cloud-certificate-manager-context
layout: provider
modified: '2026-11-11'
name: Google Cloud Certificate Manager
nav: Providers
network: true
overview: 'Google Cloud Certificate Manager publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Certificate Maps API, Certificates API, Dns Authorizations API, and 1 more. Tagged areas include Certificate Management, Certificates, Load Balancing, Security, and SSL.


  The Google Cloud Certificate Manager catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Certificate Manager''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 42 more developer resources.'
plans:
- name: Google Cloud Certificate Manager Plans Pricing
  plan_count: 5
  slug: google-cloud-certificate-manager-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 9
  name: Google Cloud Certificate Manager Rate Limits
  slug: google-cloud-certificate-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Certificate Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-certificate-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Google Cloud Certificate Manager API Rules
  rule_count: 67
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 11
  slug: google-cloud-certificate-manager-rules
scopes:
- name: Google Cloud Certificate Manager Scopes
  scope_count: 1
  slug: google-cloud-certificate-manager-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 72.8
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
    base: 69.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.79
  coverage:
    artifact_dirs: 45
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.8
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 72.7
    discoverability: 89.3
    operational_transparency: 78.6
  previous_composite: 74.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 4
    mcp: unknown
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
screenshot: https://apis.io/screenshots/google-cloud-certificate-manager/google-cloud-certificate-manager-2026-06-20T182052.png
security:
- kind: authentication
  name: Google Cloud Certificate Manager Authentication
  slug: google-cloud-certificate-manager-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Certificate Manager Domain Security
  slug: google-cloud-certificate-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Certificate Manager Vulnerability Disclosure
  slug: google-cloud-certificate-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: deploy-google-managed-certificate
  slug: google-cloud-certificate-manager-deploy-google-managed-certificate
  url: https://artifacts.apis.io/google-cloud-certificate-manager/skills/google-cloud-certificate-manager-deploy-google-managed-certificate.md
slug: google-cloud-certificate-manager
tags:
- Certificate Management
- Certificates
- Load Balancing
- Security
- SSL
- TLS
website: https://www.google.com/
---
