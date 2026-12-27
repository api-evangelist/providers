---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Contensis Agentic Access
  operation_count: 7
  slug: contensis-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: 'The Contensis Delivery API focuses on delivering content created in content types and entries to websites and applications. It is a read-only HTTP API designed for high-performance content retrieval, '
  name: Contensis Delivery API
  slug: delivery-api
- description: 'The Contensis Management API allows developers to import and manage content within content types and entries. It provides full CRUD access to content models, entries, projects, and related resources, '
  name: Contensis Management API
  slug: management-api
- description: The Contensis Image API provides real-time image manipulation and optimization features as part of the Delivery API. It supports on-the-fly transformations such as resizing, cropping, format conversio
  name: Contensis Image API
  slug: image-api
- baseURL: https://cms-{alias}.cloud.contensis.com
  baseurl_source: declared
  description: The Content Types API from Contensis — 2 operation(s) for content types.
  name: Contensis Content Types API
  phrasing_intents:
  - id: getApiDeliveryProjectsByProjectIdContenttypes
    intent: List content types in a project
    question: Which content types are defined in my Contensis project?
  - id: getApiDeliveryProjectsByProjectIdContenttypesByContentTypeId
    intent: Get one content type
    question: What fields does a specific content type have?
  phrasing_ops: 2
  slug: contensis-content-types-api
- baseURL: https://cms-{alias}.cloud.contensis.com
  baseurl_source: declared
  description: The Entries API from Contensis — 3 operation(s) for entries.
  name: Contensis Entries API
  phrasing_intents:
  - id: getApiDeliveryProjectsByProjectIdEntries
    intent: List entries in a project
    question: How do I list all entries in a Contensis project?
  - id: getApiDeliveryProjectsByProjectIdEntriesByEntryId
    intent: Get a single entry
    question: How do I fetch one entry by its ID?
  - id: getApiDeliveryProjectsByProjectIdEntriesSearch
    intent: Search entries in a project
    question: How do I search entries in a project by a keyword?
  phrasing_ops: 3
  slug: contensis-entries-api
- baseURL: https://cms-{alias}.cloud.contensis.com
  baseurl_source: declared
  description: The Projects API from Contensis — 1 operation(s) for projects.
  name: Contensis Projects API
  phrasing_intents:
  - id: getApiDeliveryProjectsByProjectId
    intent: Get a delivery project
    question: What does a delivery project contain?
  phrasing_ops: 1
  slug: contensis-projects-api
- baseURL: https://cms-{alias}.cloud.contensis.com
  baseurl_source: declared
  description: The Taxonomy API from Contensis — 1 operation(s) for taxonomy.
  name: Contensis Taxonomy API
  phrasing_intents:
  - id: getApiDeliveryProjectsByProjectIdTaxonomyNodes
    intent: List taxonomy nodes
    question: What categories and terms are in my project's taxonomy?
  phrasing_ops: 1
  slug: contensis-taxonomy-api
artifact_total: 23
asyncapis:
- description: ''
  name: Contensis Webhooks
  slug: contensis-webhooks
collections:
- collection_type: open
  name: Contensis Delivery API (HTTP) Content Types API
  slug: open-contensis-content-types-api
- collection_type: open
  name: Contensis Delivery API (HTTP) Content Types Entries API
  slug: open-contensis-entries-api
- collection_type: open
  name: Contensis Delivery API (HTTP) Content Types Projects API
  slug: open-contensis-projects-api
- collection_type: open
  name: Contensis Delivery API (HTTP) Content Types Taxonomy API
  slug: open-contensis-taxonomy-api
- collection_type: open
  name: Contensis Delivery API (HTTP)
  slug: open-contensis
common:
- group: other
  href: https://artifacts.apis.io/contensis/capabilities/contensis-capability-edges.yml
  title: Contensis Business Capability Map
  type: CapabilityMap
  url: capabilities/contensis-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/contensis/finops/contensis-finops.yml
  title: ''
  type: FinOps
  url: finops/contensis-finops.yml
- group: agent
  href: https://artifacts.apis.io/contensis/agentic-access/contensis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contensis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/contensis/security/contensis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/contensis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/contensis/security/contensis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/contensis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contensis/security/contensis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contensis-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contensis
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/contensis
- group: company
  title: ''
  type: Website
  url: https://www.contensis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.contensis.com/help-and-docs/apis
- group: company
  title: ''
  type: Blog
  url: https://www.contensis.com/community/blog
- group: operate
  title: ''
  type: Community
  url: https://www.contensis.com/community
- group: operate
  title: ''
  type: Support
  url: https://www.contensis.com/help-and-docs
- group: build
  href: https://artifacts.apis.io/contensis/packages/contensis-packages.yml
  title: ''
  type: Packages
  url: packages/contensis-packages.yml
- group: build
  href: https://artifacts.apis.io/contensis/packages/contensis-packages.yml
  title: ''
  type: SDKs
  url: packages/contensis-packages.yml
- group: build
  href: https://artifacts.apis.io/contensis/cli/contensis-cli.yml
  title: ''
  type: CLI
  url: cli/contensis-cli.yml
- group: design
  href: https://artifacts.apis.io/contensis/components/contensis-components.yml
  title: ''
  type: Components
  url: components/contensis-components.yml
- group: agent
  href: https://artifacts.apis.io/contensis/well-known/contensis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contensis-well-known.yml
- group: auth
  href: https://artifacts.apis.io/contensis/well-known/contensis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/contensis-security.txt
- group: auth
  href: https://artifacts.apis.io/contensis/security/contensis-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/contensis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contensis/conformance/contensis-conformance.yml
  title: ''
  type: Compliance
  url: conformance/contensis-conformance.yml
- group: design
  href: https://artifacts.apis.io/contensis/conformance/contensis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contensis-conformance.yml
- group: auth
  href: https://artifacts.apis.io/contensis/authentication/contensis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contensis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/contensis/scopes/contensis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/contensis-scopes.yml
- group: design
  href: https://artifacts.apis.io/contensis/errors/contensis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contensis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contensis/conventions/contensis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contensis-conventions.yml
- group: design
  href: https://artifacts.apis.io/contensis/lifecycle/contensis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contensis-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zengenti.cloud/
- group: operate
  href: https://artifacts.apis.io/contensis/changelog/contensis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/contensis-changelog.yml
- group: design
  href: https://artifacts.apis.io/contensis/data-model/contensis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contensis-data-model.yml
- group: design
  href: https://artifacts.apis.io/contensis/asyncapi/contensis-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/contensis-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/contensis/mcp/contensis-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/contensis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/contensis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/contensis/llms/contensis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contensis-llms.txt
- group: commercial
  href: https://artifacts.apis.io/contensis/plans/contensis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contensis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/contensis/rate-limits/contensis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contensis-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.contensis.com/help-and-docs/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.contensis.com/help-and-docs/developers/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.contensis.com/help-and-docs/guides/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.contensis.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.contensis.com/contact-us/request-demo
- group: start
  title: ''
  type: Login
  url: https://www.contensis.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.contensis.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.contensis.com/privacy-and-cookies
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.contensis.com/support
- group: commercial
  href: https://artifacts.apis.io/contensis/terms/contensis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contensis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contensis/privacy/contensis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contensis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contensis/compliance/contensis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/contensis-compliance.yml
- group: other
  href: https://artifacts.apis.io/contensis/eligibility/contensis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contensis-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/contensis/data-license/contensis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contensis-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/contensis/he-content-skills
created: '2024-11-13'
description: Contensis is an enterprise-level Content Management System (CMS) developed by Zengenti, designed to help organizations create, manage, and deliver digital content across multiple platforms and devices through HTTP, JavaScript, and .Net APIs.
finops:
- has_sources: true
  method: derived
  name: Contensis Finops
  primary_unit: ''
  service_category: ''
  slug: contensis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/contensis.png
layout: provider
modified: '2026-09-06'
name: Contensis
nav: Providers
network: true
overview: 'Contensis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Content Types API, Entries API, Projects API, and 4 more. Tagged areas include CMS, Content, Headless CMS, Content Management, and Digital Experience Platform.


  The Contensis catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Contensis'' developer surface includes documentation, engineering blog, support, CLI, authentication, changelog, API reference, and 44 more developer resources.'
plans:
- name: Contensis Plans Pricing
  plan_count: 0
  slug: contensis-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Contensis Rate Limits
  slug: contensis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Contensis API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: contensis-rules
scopes:
- name: Contensis Scopes
  scope_count: 5
  slug: contensis-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.29
      facet: regulatory
      mean: 18.4
      score: 47.0
      weight: 0.15
    base: 59.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.82
  coverage:
    artifact_dirs: 43
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 50.9
    developer_ergonomics: 79.1
    discoverability: 83.9
    operational_transparency: 42.9
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/contensis/contensis-2026-06-20T174925.png
security:
- kind: authentication
  name: Contensis Authentication
  slug: contensis-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Contensis Domain Security
  slug: contensis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Contensis Vulnerability Disclosure
  slug: contensis-vulnerability-disclosure
  summary_line: security.txt
- kind: trust-center
  name: Contensis Trust Center
  slug: contensis-trust-center
  summary_line: ISO 27001
slug: contensis
tags:
- CMS
- Content
- Headless CMS
- Content Management
- Digital Experience Platform
- Content Delivery
- Webhook
- Higher Education
website: https://www.contensis.com/
---
