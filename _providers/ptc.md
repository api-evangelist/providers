---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-11-28'
api_count: 7
apis:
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
- baseURL: https://vws.vuforia.com
  baseurl_source: declared
  description: 'PTC API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: PTC API
  slug: ptc-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/ptc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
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
- group: operate
  href: https://artifacts.apis.io/ptc/changelog/ptc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ptc-changelog.yml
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
coverage:
  checked: '2026-11-17'
  detail: OpenAPI spec endpoints on api.arenasolutions.com returned HTTP 401 (authentication required) and HTTP 404, showing the API contracts are behind auth.
  evidence:
  - status: 401
    url: https://api.arenasolutions.com/v1/swagger.json
  - status: 404
    url: https://api.arenasolutions.com/openapi.json
  reason: auth-required
  state: gated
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
jsonld:
- class_count: 15
  name: Ptc Context
  property_count: 18
  slug: ptc-context
layout: provider
modified: '2026-06-13'
name: PTC
nav: Providers
network: true
overview: 'PTC is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Windchill REST Services, Arena PLM REST API, and 5 more. Tagged areas include Industrial IoT, PLM, Augmented Reality, Field Service Management, and Manufacturing.


  The PTC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PTC''s developer surface includes changelog, support, getting-started guide, documentation, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: PTC Plans Pricing
  plan_count: 9
  slug: ptc-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 6
  name: PTC Rate Limits
  slug: ptc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: PTC API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 2
  slug: ptc-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    base: 46.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.13
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 28.1
    developer_ergonomics: 54.2
    discoverability: 64.3
    operational_transparency: 50.0
  previous_composite: 49.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ptc/ptc-2026-06-20T192239.png
security:
- kind: domain-security
  name: PTC Domain Security
  slug: ptc-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: PTC Trust Center
  slug: ptc-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP
skill_count: 2
skills:
- name: ptc-create-advanced-model-target-dataset
  slug: ptc-create-advanced-model-target-dataset
- name: ptc-oauth2-obtain-token
  slug: ptc-oauth2-obtain-token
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
