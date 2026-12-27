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
    operation_distinctiveness: mostly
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
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Google Cloud KMS Agentic Access
  operation_count: 91
  slug: google-cloud-kms-agentic-access
  summary_line: 91 operations · 48 acting
api_count: 5
apis:
- baseURL: https://cloudkms.googleapis.com
  baseurl_source: declared
  description: The Folders API from Google Cloud KMS — 3 operation(s) for folders.
  name: Google Cloud KMS Folders API
  phrasing_intents:
  - id: cloudkms.folders.updateKajPolicyConfig
    intent: Update a folder's key access justification policy
    question: How do I change the default access justification policy on a folder?
  - id: cloudkms.folders.getKajPolicyConfig
    intent: Get a folder's key access justification policy
    question: What access justification policy is set on a folder?
  - id: cloudkms.folders.getAutokeyConfig
    intent: Get a folder's Autokey configuration
    question: Where does Autokey create keys for a folder's descendant projects?
  - id: cloudkms.folders.updateAutokeyConfig
    intent: Update a folder's Autokey configuration
    question: How do I point Autokey to a different key project for a folder?
  - id: cloudkms.folders.showEffectiveAutokeyConfig
    intent: Show the effective Autokey config for a folder
    question: What Autokey configuration actually applies to a folder's projects?
  phrasing_ops: 5
  slug: google-cloud-kms-folders-api
- baseURL: https://cloudkms.googleapis.com
  baseurl_source: declared
  description: The Organizations API from Google Cloud KMS — 2 operation(s) for organizations.
  name: Google Cloud KMS Organizations API
  phrasing_intents:
  - id: cloudkms.organizations.getKajPolicyConfig
    intent: Get the KeyAccessJustifications policy config
    question: What default justification reasons are set for key access in my organization?
  - id: cloudkms.organizations.updateKajPolicyConfig
    intent: Update the KeyAccessJustifications policy config
    question: How do I change the default justification reasons for key access in an organization?
  - id: kmsinventory.organizations.protectedResources.search
    intent: Find resources protected by a CryptoKey
    question: Which resources in my organization are protected by a given CryptoKey?
  phrasing_ops: 3
  slug: google-cloud-kms-organizations-api
- baseURL: https://cloudkms.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud KMS — 65 operation(s) for projects.
  name: Google Cloud KMS Projects API
  phrasing_intents:
  - id: cloudkms.projects.showEffectiveKeyAccessJustificationsEnrollmentConfig
    intent: Get the key access justification enrollment config
    question: Is key access justification enrollment turned on for my project?
  - id: cloudkms.projects.getKajPolicyConfig
    intent: Get the key access justification policy config
    question: What key access justification policy is set on my project?
  - id: cloudkms.projects.updateKajPolicyConfig
    intent: Update the key access justification policy config
    question: How do I change the key access justification policy on a project?
  - id: cloudkms.projects.showEffectiveKeyAccessJustificationsPolicyConfig
    intent: Get the effective key access justification policy
    question: Which key access justification policy applies to my project?
  - id: cloudkms.projects.showEffectiveAutokeyConfig
    intent: Get the effective Autokey config
    question: What Autokey configuration applies to my project?
  - id: cloudkms.projects.getAutokeyConfig
    intent: Get the Autokey config
    question: Where does Autokey create keys for my project?
  - id: cloudkms.projects.updateAutokeyConfig
    intent: Update the Autokey config
    question: How do I change where Autokey creates keys for a folder?
  - id: cloudkms.projects.locations.getEkmConfig
    intent: Get the EKM config for a location
    question: Which external key manager connection is the default for a location?
  phrasing_ops: 83
  slug: google-cloud-kms-projects-api
artifact_total: 32
collections:
- collection_type: postman
  name: Google Cloud KMS Crypto Keys API
  slug: postman-google-cloud-kms-crypto-keys-api
- collection_type: postman
  name: Google Cloud KMS Crypto Keys Crypto Operations API
  slug: postman-google-cloud-kms-crypto-operations-api
- collection_type: postman
  name: Google Cloud KMS Crypto Keys Key Rings API
  slug: postman-google-cloud-kms-key-rings-api
- collection_type: open
  name: Google Cloud KMS Crypto Keys API
  slug: open-google-cloud-kms-crypto-keys-api
- collection_type: open
  name: Google Cloud KMS Crypto Keys Crypto Operations API
  slug: open-google-cloud-kms-crypto-operations-api
- collection_type: open
  name: Google Cloud KMS Crypto Keys Key Rings API
  slug: open-google-cloud-kms-key-rings-api
- collection_type: open
  name: Google Cloud KMS API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-kms/rules/google-cloud-kms-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-kms-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-kms/rules/google-cloud-kms-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-kms-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-kms/json-ld/google-cloud-kms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-kms-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-kms/vocabulary/google-cloud-kms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-kms-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-kms/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-kms/data-model/google-cloud-kms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-kms-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-kms/cli/google-cloud-kms-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-kms-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-kms/changelog/google-cloud-kms-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-kms-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-kms/conventions/google-cloud-kms-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-kms-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: design
  href: https://artifacts.apis.io/google-cloud-kms/lifecycle/google-cloud-kms-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-kms-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-kms/errors/google-cloud-kms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-kms-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-kms/conformance/google-cloud-kms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-kms-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-kms/grpc/google-cloud-kms-service.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-kms-service.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-kms/grpc/google-cloud-kms-resources.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-kms-resources.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-kms/grpc/google-cloud-kms-hsm_management.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-kms-hsm_management.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-kms/grpc/google-cloud-kms-ekm_service.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-kms-ekm_service.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-kms/grpc/google-cloud-kms-autokey_admin.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-kms-autokey_admin.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-kms/grpc/google-cloud-kms-autokey.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-kms-autokey.proto
- group: agent
  href: https://artifacts.apis.io/google-cloud-kms/llms/google-cloud-kms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-kms-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-kms/well-known/google-cloud-kms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-kms-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-kms/well-known/google-cloud-kms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-kms-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-kms/hosts/google-cloud-kms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-kms-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-kms/packages/google-cloud-kms-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-kms-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-kms/packages/google-cloud-kms-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-kms-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-936399807:1794450185646659
- group: commercial
  href: https://artifacts.apis.io/google-cloud-kms/plans/google-cloud-kms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-kms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-kms/rate-limits/google-cloud-kms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-kms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-kms/finops/google-cloud-kms-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-kms-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-kms/capabilities/google-cloud-kms-capability-edges.yml
  title: Google Cloud KMS Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-kms-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-kms/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-kms/agentic-access/google-cloud-kms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-kms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-kms/security/google-cloud-kms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-kms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-kms/security/google-cloud-kms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-kms-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-kms/authentication/google-cloud-kms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-kms-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-kms/scopes/google-cloud-kms-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-kms-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/kms
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/kms/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/kms/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/kms/docs/iam
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/kms/pricing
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
  url: https://cloud.google.com/kms/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-kms/json-ld/context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-kms/terms/google-cloud-kms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-kms-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-kms/data-license/google-cloud-kms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-kms-data-license.yml
created: '2026-03-13'
description: Google Cloud Key Management Service (KMS) allows you to create, import, and manage cryptographic keys and perform cryptographic operations in a central cloud service. It supports encryption, decryption, signing, and verification using symmetric and asymmetric keys for securing data and workloads.
finops:
- has_sources: true
  method: derived
  name: Google Cloud KMS Finops
  primary_unit: active key version per hour
  service_category: ''
  slug: google-cloud-kms-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-kms.png
json_schemas:
- name: CryptoKey
  property_count: 10
  slug: crypto-key
- name: AutokeyConfig
  property_count: 5
  slug: google-cloud-kms-autokey-config
- name: GoogleCloudKmsInventoryV1ListCryptoKeysResponse
  property_count: 2
  slug: google-cloud-kms-google-cloud-kms-inventory-v1-list-crypto-keys-response
- name: GoogleCloudKmsInventoryV1ProtectedResourcesSummary
  property_count: 7
  slug: google-cloud-kms-google-cloud-kms-inventory-v1-protected-resources-summary
- name: GoogleCloudKmsInventoryV1SearchProtectedResourcesResponse
  property_count: 2
  slug: google-cloud-kms-google-cloud-kms-inventory-v1-search-protected-resources-response
- name: KeyAccessJustificationsPolicyConfig
  property_count: 3
  slug: google-cloud-kms-key-access-justifications-policy-config
- name: KeyRing
  property_count: 2
  slug: google-cloud-kms-key-ring
- name: ShowEffectiveAutokeyConfigResponse
  property_count: 3
  slug: google-cloud-kms-show-effective-autokey-config-response
jsonld:
- class_count: 3
  name: context Context
  property_count: 0
  slug: context
- class_count: 98
  name: Google Cloud Kms Context
  property_count: 202
  slug: google-cloud-kms-context
layout: provider
modified: '2026-05-19'
name: Google Cloud KMS
nav: Providers
network: true
overview: 'Google Cloud KMS publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Folders API, Organizations API, and Projects API. Tagged areas include Cryptography, Encryption, Google Cloud, Key Management, and KMS.


  The Google Cloud KMS catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud KMS''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 46 more developer resources.'
plans:
- name: Google Cloud KMS Plans Pricing
  plan_count: 9
  slug: google-cloud-kms-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Google Cloud KMS Rate Limits
  slug: google-cloud-kms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud KMS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-kms-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Cloud KMS API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 5
  slug: google-cloud-kms-rules
scopes:
- name: Google Cloud KMS Scopes
  scope_count: 2
  slug: google-cloud-kms-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.9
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
    base: 71.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.88
  coverage:
    artifact_dirs: 44
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 75.7
    discoverability: 89.3
    operational_transparency: 78.6
  previous_composite: 74.9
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
screenshot: https://apis.io/screenshots/google-cloud-kms/google-cloud-kms-2026-06-20T182123.png
security:
- kind: authentication
  name: Google Cloud KMS Authentication
  slug: google-cloud-kms-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud KMS Domain Security
  slug: google-cloud-kms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud KMS Vulnerability Disclosure
  slug: google-cloud-kms-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: google-cloud-kms-destroy-restore-key-version
  slug: google-cloud-kms-destroy-restore-key-version
  url: https://artifacts.apis.io/google-cloud-kms/skills/google-cloud-kms-destroy-restore-key-version.md
- name: google-cloud-kms-encrypt-decrypt
  slug: google-cloud-kms-encrypt-decrypt
  url: https://artifacts.apis.io/google-cloud-kms/skills/google-cloud-kms-encrypt-decrypt.md
slug: google-cloud-kms
tags:
- Cryptography
- Encryption
- Google Cloud
- Key Management
- KMS
- Security
website: https://www.google.com/
---
