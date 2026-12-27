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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 100
  human_in_the_loop: 0
  name: PTC Agentic Access
  operation_count: 224
  slug: ptc-agentic-access
  summary_line: 224 operations · 100 acting
api_count: 1
apis:
- baseURL: https://codebeamer.com/cb/api
  baseurl_source: declared
  description: REST API for PTC Codebeamer, the application lifecycle management platform PTC uses for requirements, risk, test and variant management in regulated product development, including functional safety co
  name: Codebeamer Swagger V3 REST API
  slug: codebeamer-swagger-v3-rest-api
- description: The ThingWorx Industrial IoT platform REST API enables developers to interact with Things, Properties, Services, Events, and Subscriptions via HTTP. Authentication uses an AppKey passed as an HTTP hea
  name: ThingWorx REST API
  slug: thingworx-rest-api
- description: Windchill PLM REST Services provide OData-compliant REST API access to product lifecycle management data including product structures, change management, documents, and configuration management. The A
  name: Windchill REST Services
  slug: windchill-rest-services
- description: Arena PLM REST API v1 provides full programmatic access to Arena's cloud-based PLM capabilities including Bill of Materials management, change management, quality, and compliance. Full OpenAPI/Swagger
  name: Arena PLM REST API
  slug: arena-plm-rest-api
- description: The Vuforia Engine Web API provides HTTPS REST access to cloud-based augmented reality capabilities including Cloud Image Recognition, Cloud Area Targets, and license management for building AR applic
  name: Vuforia Engine Web API
  slug: vuforia-engine-web-api
- description: 'ServiceMax REST API (Max REST API) enables integration with ServiceMax field service management capabilities including work orders, scheduling, service boards, and field metadata management. Built on '
  name: ServiceMax Max REST API
  slug: servicemax-max-rest-api
- description: The Kepware KEPServerEX Configuration API is a local REST API that enables programmatic configuration of the industrial connectivity server including channels, devices, tags, and IoT Gateway agents. A
  name: Kepware Configuration REST API
  slug: kepware-configuration-rest-api
- description: 'PTC API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: PTC API
  slug: ptc-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/ptc/agentic-access/ptc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ptc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ptc/errors/ptc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ptc-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/ptc/authentication/ptc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ptc-authentication.yml
- group: design
  href: https://artifacts.apis.io/ptc/rules/ptc-rules.yml
  title: ''
  type: Spectral
  url: rules/ptc-rules.yml
- group: design
  href: https://artifacts.apis.io/ptc/json-ld/ptc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ptc-context.jsonld
- group: design
  href: https://artifacts.apis.io/ptc/vocabulary/ptc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ptc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ptc/data-model/ptc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ptc-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ptc.com/en/about/trust-center/
- group: design
  href: https://artifacts.apis.io/ptc/conformance/ptc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ptc-conformance.yml
- group: other
  href: https://artifacts.apis.io/ptc/hosts/ptc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ptc-hosts.yml
- group: build
  href: https://artifacts.apis.io/ptc/integrations/ptc-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ptc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ptc/vendors/ptc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ptc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.ptc.com/site/terms
- group: operate
  title: ''
  type: Support
  url: https://help.ptc.com/
- group: auth
  title: ''
  type: Security
  url: https://www.ptc.com/en/documents/security/coordinated-vulnerability-disclosure
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ptc.com/en/documents/policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.ptc.com/en/news
- group: start
  title: ''
  type: Login
  url: https://www.ptc.com/en/products/servicemax/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ptc.com/en/products/creo/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ptc.com/en/blogs/ar/onboarding-with-augmented-reality
- group: auth
  href: https://artifacts.apis.io/ptc/security/ptc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ptc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ptc/security/ptc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ptc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ptc.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ptc.com/en/support/help/thingworx_doc_resources
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/PTCInc
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ptc-arena
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/PTC-Education
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ptc
- group: company
  title: ''
  type: Blog
  url: https://www.ptc.com/en/blogs/
- group: operate
  title: ''
  type: CommunityBlog
  url: https://community.ptc.com/t5/Blog/bg-p/BWBlog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ptc.com/en/products/vuforia/vuforia-engine/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ptc.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ptc.io/
- group: other
  title: ''
  type: X
  url: https://x.com/ptc
- group: other
  title: ''
  type: SocialMedia
  url: https://www.ptc.com/en/about/social-media
- group: commercial
  href: https://artifacts.apis.io/ptc/plans/ptc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ptc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ptc/rate-limits/ptc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ptc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ptc/finops/ptc-finops.yml
  title: ''
  type: FinOps
  url: finops/ptc-finops.yml
- group: other
  href: https://artifacts.apis.io/ptc/compliance/ptc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ptc-compliance.yml
created: '2026-06-13'
description: PTC is a global leader in product lifecycle management and industrial IoT solutions, offering platforms such as ThingWorx, Windchill, Arena, Vuforia, ServiceMax, and Kepware. Its software enables companies to design, engineer, manufacture, and service products more efficiently, driving digital transformation across the enterprise.
finops:
- has_sources: false
  method: generated
  name: PTC Finops
  primary_unit: ''
  service_category: ''
  slug: ptc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ptc.png
json_schemas:
- name: CreateChildChangeObjectRequest
  property_count: 13
  slug: ptc-create-child-change-object-request
- name: GetModeltargetsAdvanceddatasetsUuidStatusResponse
  property_count: 5
  slug: ptc-get-modeltargets-advanceddatasets-uuid-status-response
- name: GetOauth2ClientcredentialsResponse
  property_count: 2
  slug: ptc-get-oauth2-clientcredentials-response
- name: PostOauth2ClientcredentialsRequest
  property_count: 1
  slug: ptc-post-oauth2-clientcredentials-request
- name: PostOauth2ClientcredentialsResponse
  property_count: 2
  slug: ptc-post-oauth2-clientcredentials-response
- name: PostOauth2TokenRequest
  property_count: 2
  slug: ptc-post-oauth2-token-request
- name: PostOauth2TokenResponse
  property_count: 3
  slug: ptc-post-oauth2-token-response
- name: ProjectInStream
  property_count: 20
  slug: ptc-project-in-stream
- name: StreamTransformation
  property_count: 16
  slug: ptc-stream-transformation
- name: TrackerItem
  property_count: 43
  slug: ptc-tracker-item
- name: Tracker
  property_count: 25
  slug: ptc-tracker
- name: User
  property_count: 21
  slug: ptc-user
jsonld:
- class_count: 120
  name: Ptc Context
  property_count: 288
  slug: ptc-context
layout: provider
modified: '2026-06-13'
name: PTC
nav: Providers
network: true
overview: 'PTC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Codebeamer Swagger V3 REST API, Windchill REST Services, Arena PLM REST API, and 5 more. Tagged areas include Industrial IoT, PLM, Augmented Reality, Field Service Management, and Manufacturing.


  The PTC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PTC''s developer surface includes authentication, support, changelog, getting-started guide, documentation, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: PTC Plans Pricing
  plan_count: 9
  slug: ptc-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 6
  name: PTC Rate Limits
  slug: ptc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: PTC API Rules
  rule_count: 60
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 13
  slug: ptc-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 47.7
    developer_ergonomics: 51.2
    discoverability: 58.9
    operational_transparency: 50.0
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 50.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/ptc/ptc-2026-06-20T192239.png
security:
- kind: authentication
  name: PTC Authentication
  slug: ptc-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: PTC Domain Security
  slug: ptc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PTC Trust Center
  slug: ptc-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP
skill_count: 2
skills:
- name: ptc-create-advanced-model-target-dataset
  slug: ptc-create-advanced-model-target-dataset
  url: https://artifacts.apis.io/ptc/skills/ptc-create-advanced-model-target-dataset.md
- name: ptc-oauth2-obtain-token
  slug: ptc-oauth2-obtain-token
  url: https://artifacts.apis.io/ptc/skills/ptc-oauth2-obtain-token.md
slug: ptc
tags:
- Industrial IoT
- PLM
- Augmented Reality
- Field Service Management
- Manufacturing
- CAD
- Digital Transformation
- Industrial
website: https://www.ptc.com
---
