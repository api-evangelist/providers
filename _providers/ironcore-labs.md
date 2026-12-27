---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: http://localhost:3000/api
  baseurl_source: spec
  description: Assignments between KMS configurations and tenants
  name: IronCore Labs Configuration Assignment API
  phrasing_intents:
  - id: get-tenants-tenantId-assignments
    intent: List KMS assignments for a tenant
    question: Which KMS configurations are assigned to a tenant?
  - id: get-kms-configs-kmsConfigId-assignments
    intent: List tenants assigned to a KMS configuration
    question: Which tenants use a given KMS configuration?
  - id: get-kms-configs-kmsConfigId-tenants-tenantId
    intent: Get a tenant's KMS assignment
    question: What KMS configuration is a tenant assigned to?
  - id: post-kms-configs-kmsConfigId-tenants-tenantId
    intent: Assign a KMS configuration to a tenant
    question: How do I assign a KMS configuration to a tenant?
  - id: put-kms-configs-kmsConfigId-tenants-tenantId
    intent: Update a tenant's KMS assignment
    question: How do I make a KMS configuration the primary one for a tenant?
  - id: delete-kms-configs-kmsConfigId-tenants-tenantId
    intent: Remove a tenant's KMS assignment
    question: How do I stop a tenant from using a KMS configuration?
  phrasing_ops: 6
  slug: ironcore-labs-configuration-assignment-api
- baseURL: http://localhost:3000/api
  baseurl_source: spec
  description: KMS configurations from different providers (AWS, Azure, GCP, Thales)
  name: IronCore Labs KMS Configuration API
  phrasing_intents:
  - id: get-kms-configs
    intent: List KMS configurations
    question: Which KMS configurations does my vendor account own?
  - id: post-kms-configs
    intent: Create a KMS configuration
    question: How do I add a new KMS configuration for my tenants?
  - id: get-kms-configs-kmsConfigId
    intent: Get a KMS configuration
    question: What are the details of a specific KMS configuration?
  - id: put-kms-configs-kmsConfigId
    intent: Update a KMS configuration
    question: How do I change the encrypted data of an existing KMS config?
  - id: delete-kms-configs-kmsConfigId
    intent: Delete a KMS configuration
    question: How do I delete a KMS configuration?
  phrasing_ops: 5
  slug: ironcore-labs-kms-configuration-api
- baseURL: http://localhost:3000/api
  baseurl_source: spec
  description: Label shared between service account configs and tenants. Controls where KMS configurations can be sent.
  name: IronCore Labs Tag API
  phrasing_intents:
  - id: get-tags
    intent: List organization tags
    question: Which tags has my organization created?
  - id: post-tags
    intent: Create a tag
    question: How do I create a tag to group tenants?
  - id: post-tags-tagId-tenants
    intent: Assign a tag to tenants
    question: How do I give tenants access to a KMS configuration by tagging them?
  - id: delete-tags-tagId-tenants
    intent: Remove a tag from tenants
    question: How do I stop tenants from accessing a KMS configuration by removing their tag?
  phrasing_ops: 4
  slug: ironcore-labs-tag-api
- baseURL: http://localhost:3000/api
  baseurl_source: spec
  description: Vendor tenants managed by the Config Broker
  name: IronCore Labs Tenant API
  phrasing_intents:
  - id: post-tenants-v2
    intent: Create a tenant with tags (v2)
    question: Can I create a tenant and assign it tags in one call?
  - id: post-tenants-v1
    intent: Create a tenant with the default tag (v1)
    question: Is there an older endpoint that gives a new tenant the vendor's default tag?
  - id: get-tenants
    intent: List tenants
    question: Which tenants are connected to my vendor organization?
  - id: post-tenants-tenantId-invite
    intent: Resend a tenant's invite email
    question: Can I resend the invitation email to a tenant admin?
  - id: delete-tenants-tenantId
    intent: Delete a tenant
    question: How do I disconnect from a tenant organization?
  - id: put-tenants-tenantId
    intent: Update a tenant's name, leasing or tags
    question: Can I change a tenant's name or key leasing requirement?
  - id: get-tenants-tenantId
    intent: Get a tenant's details
    question: What is the status of a specific tenant?
  phrasing_ops: 7
  slug: ironcore-labs-tenant-api
- baseURL: http://localhost:3000/api
  baseurl_source: spec
  description: Tenant secrets created by the TSP and stored in the Config Broker
  name: IronCore Labs Tenant Secret API
  phrasing_intents:
  - id: post-1-tenants-secrets
    intent: List tenant secrets
    question: Which tenant secrets have been rotated recently?
  - id: post-1-tenants-tenantId-secrets-rotate-begin
    intent: Start rotating a tenant secret
    question: How do I begin rotating a tenant's secret?
  - id: post-1-tenants-tenantId-secrets-rotate-commit
    intent: Finish rotating a tenant secret
    question: How do I commit a tenant secret rotation?
  phrasing_ops: 3
  slug: ironcore-labs-tenant-secret-api
artifact_total: 17
collections:
- collection_type: open
  name: Vendor API Bridge Configuration Assignment API
  slug: open-ironcore-labs-configuration-assignment-api
- collection_type: open
  name: Vendor API Bridge Configuration Assignment KMS Configuration API
  slug: open-ironcore-labs-kms-configuration-api
- collection_type: open
  name: Vendor API Bridge Configuration Assignment Tag API
  slug: open-ironcore-labs-tag-api
- collection_type: open
  name: Vendor API Bridge Configuration Assignment Tenant API
  slug: open-ironcore-labs-tenant-api
- collection_type: open
  name: Vendor API Bridge Configuration Assignment Tenant Secret API
  slug: open-ironcore-labs-tenant-secret-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ironcore-labs/overview
- group: other
  href: https://artifacts.apis.io/ironcore-labs/capabilities/ironcore-labs-capability-edges.yml
  title: IronCore Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/ironcore-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ironcore-labs/overlays/ironcore-labs-vendor-bridge-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ironcore-labs-vendor-bridge-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/ironcore-labs/terms/ironcore-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ironcore-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ironcore-labs/privacy/ironcore-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ironcore-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ironcore-labs/compliance/ironcore-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ironcore-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/ironcore-labs/eligibility/ironcore-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ironcore-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ironcore-labs/ai-preferences/ironcore-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ironcore-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ironcore-labs/data-license/ironcore-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ironcore-labs-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://ironcorelabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ironcorelabs.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://ironcorelabs.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://ironcorelabs.com/docs/saas-shield/vendor-api/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://ironcorelabs.com/docs/data-control-platform/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://ironcorelabs.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://ironcorelabs.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IronCoreLabs
- group: operate
  title: ''
  type: Support
  url: https://github.com/IronCoreLabs/community
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ironcorelabs.com/trust-center/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ironcorelabs.com/trust-center/privacy/
- group: docs
  href: https://artifacts.apis.io/ironcore-labs/openapi/_original/ironcore-labs-vendor-bridge-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/ironcore-labs-vendor-bridge-openapi.yml
- group: auth
  href: https://artifacts.apis.io/ironcore-labs/authentication/ironcore-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ironcore-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/ironcore-labs/conventions/ironcore-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ironcore-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/ironcore-labs/errors/ironcore-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ironcore-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ironcore-labs/lifecycle/ironcore-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ironcore-labs-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://ironcorelabs.github.io/upptime/
- group: operate
  title: ''
  type: Deprecation
  url: https://ironcorelabs.com/docs/saas-shield/vendor-api/changelog/
- group: operate
  href: https://artifacts.apis.io/ironcore-labs/changelog/ironcore-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ironcore-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/ironcore-labs/data-model/ironcore-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ironcore-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/ironcore-labs/conformance/ironcore-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ironcore-labs-conformance.yml
- group: build
  href: https://artifacts.apis.io/ironcore-labs/packages/ironcore-labs-packages.yml
  title: ''
  type: Packages
  url: packages/ironcore-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ironcore-labs/packages/ironcore-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/ironcore-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ironcore-labs/cli/ironcore-labs-cli.yml
  title: ''
  type: CLI
  url: cli/ironcore-labs-cli.yml
- group: agent
  href: https://artifacts.apis.io/ironcore-labs/mcp/ironcore-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ironcore-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ironcore-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ironcore-labs/llms/ironcore-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ironcore-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/ironcore-labs/well-known/ironcore-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ironcore-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ironcore-labs/well-known/ironcore-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ironcore-labs-security.txt
- group: auth
  href: https://artifacts.apis.io/ironcore-labs/security/ironcore-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ironcore-labs-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://ironcorelabs.com/trust-center/bug-bounty-program/
- group: auth
  href: https://artifacts.apis.io/ironcore-labs/security/ironcore-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironcore-labs-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://ironcorelabs.com/trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://ironcorelabs.com/trust-center/
created: '2026-07-17'
description: IronCore Labs builds application-layer encryption tools that keep sensitive data private while it stays usable. Its products include SaaS Shield (tenant-controlled envelope encryption with customer-managed keys / BYOK for multi-tenant SaaS), Cloaked Search (a transparent encrypting proxy for Elasticsearch and OpenSearch), Cloaked AI (encryption of vector embeddings for AI/RAG workloads while preserving similarity search), the Data Control Platform (end-to-end encryption SDKs where the end user holds the key), and an S3 Proxy for per-tenant object encryption. Developers integrate through the unified IronCore Alloy SDK (Rust, Python, Java, Kotlin), the legacy Tenant Security Client (Node.js, Go, PHP), and the self-hosted Vendor API Bridge REST API for programmatic tenant and KMS configuration management.
image: https://ironcorelabs.com/images/blog/generic-ironcore-graphic-hero.jpg
layout: provider
modified: '2026-07-19'
name: IronCore Labs
nav: Providers
network: true
overview: 'IronCore Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Configuration Assignment API, KMS Configuration API, Tag API, and 2 more. Tagged areas include Company, Encryption, Privacy, Security, and Application-Layer Encryption.


  The IronCore Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  IronCore Labs'' developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, authentication, and 36 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: IronCore Labs API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 9
  slug: ironcore-labs-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.17
      facet: regulatory
      mean: 15.1
      score: 36.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.13
  coverage:
    artifact_dirs: 36
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 66.8
    developer_ergonomics: 75.0
    discoverability: 64.3
    operational_transparency: 45.2
  previous_composite: 60.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ironcore-labs/ironcore-labs-2026-07-25T222920.png
security:
- kind: authentication
  name: IronCore Labs Authentication
  slug: ironcore-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IronCore Labs Domain Security
  slug: ironcore-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: IronCore Labs Vulnerability Disclosure
  slug: ironcore-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: IronCore Labs Trust Center
  slug: ironcore-labs-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Provision a SaaS Shield tenant with customer-managed keys
  slug: ironcore-labs-provision-tenant
  url: https://artifacts.apis.io/ironcore-labs/skills/ironcore-labs-provision-tenant.md
- name: Rotate a tenant secret
  slug: ironcore-labs-rotate-tenant-secret
  url: https://artifacts.apis.io/ironcore-labs/skills/ironcore-labs-rotate-tenant-secret.md
slug: ironcore-labs
tags:
- Company
- Encryption
- Privacy
- Security
- Application-Layer Encryption
- Key Management
- Cryptography
- Artificial Intelligence
- Software-as-a-Service
website: https://ironcorelabs.com/
---
