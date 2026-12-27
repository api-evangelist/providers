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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Gravitee provides an API Management platform with features for agents, security, and event streams.
  name: Gravitee API Management
  slug: gravitee-api-management
- description: Gravitee.io API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: Gravitee.io API
  slug: graviteeio-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/graviteeio/capabilities/graviteeio-capability-edges.yml
  title: Gravitee.io Business Capability Map
  type: CapabilityMap
  url: capabilities/graviteeio-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://community.gravitee.io/c/support/11
- group: operate
  href: https://artifacts.apis.io/graviteeio/rate-limits/graviteeio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/graviteeio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/graviteeio/plans/graviteeio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graviteeio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/graviteeio/rules/graviteeio-rules.yml
  title: ''
  type: Spectral
  url: rules/graviteeio-rules.yml
- group: design
  href: https://artifacts.apis.io/graviteeio/json-ld/graviteeio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/graviteeio-context.jsonld
- group: design
  href: https://artifacts.apis.io/graviteeio/vocabulary/graviteeio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/graviteeio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/graviteeio/data-model/graviteeio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/graviteeio-data-model.yml
- group: build
  href: https://artifacts.apis.io/graviteeio/cli/graviteeio-cli.yml
  title: ''
  type: CLI
  url: cli/graviteeio-cli.yml
- group: operate
  href: https://artifacts.apis.io/graviteeio/changelog/graviteeio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/graviteeio-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gravitee.io/
- group: design
  href: https://artifacts.apis.io/graviteeio/conformance/graviteeio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graviteeio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/graviteeio/llms/graviteeio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graviteeio-llms.txt
- group: agent
  href: https://artifacts.apis.io/graviteeio/well-known/graviteeio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graviteeio-well-known.yml
- group: other
  href: https://artifacts.apis.io/graviteeio/hosts/graviteeio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graviteeio-hosts.yml
- group: other
  href: https://artifacts.apis.io/graviteeio/vendors/graviteeio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graviteeio-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gravitee.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.gravitee.io/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gravitee-io
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.gravitee.io/event-stream-management/apis/kafka-services/follow-the-setup-checklist
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gravitee.io/apim/3.x/apim_installguide_rest_apis_documentation.html
- group: auth
  href: https://artifacts.apis.io/graviteeio/security/graviteeio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/graviteeio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/graviteeio/security/graviteeio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graviteeio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gravitee.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.gravitee.io/platform
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gravitee.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.gravitee.io/blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.gravitee.io
  - status: 403
    url: https://equityzen.com/company/graviteeio
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gravitee.io provides an AI Agent Management Platform that enables organizations to govern, secure, and monitor AI agents, APIs, and event streams across hybrid environments. The platform offers API Management, Agent Management, Identity & Access Management, and AI-specific controls, helping enterprises ensure compliance, visibility, and cost control while scaling AI workloads.
image: https://a.storyblok.com/f/291065726298681/4961x2776/947c1d3088/outline-g-2.png/m/1200x630
json_schemas:
- name: GetApiProductsApiproductidResponse
  property_count: 11
  slug: graviteeio-get-api-products-apiproductid-response
- name: PostApiProductsApiproductidPlansRequest
  property_count: 4
  slug: graviteeio-post-api-products-apiproductid-plans-request
- name: PostApiProductsApiproductidPlansResponse
  property_count: 14
  slug: graviteeio-post-api-products-apiproductid-plans-response
- name: PostApiProductsRequest
  property_count: 4
  slug: graviteeio-post-api-products-request
- name: PostApiProductsResponse
  property_count: 9
  slug: graviteeio-post-api-products-response
- name: PostApisRequest
  property_count: 4
  slug: graviteeio-post-apis-request
- name: PutApiProductsApiproductidRequest
  property_count: 6
  slug: graviteeio-put-api-products-apiproductid-request
- name: PutApiProductsApiproductidResponse
  property_count: 10
  slug: graviteeio-put-api-products-apiproductid-response
jsonld:
- class_count: 10
  name: Graviteeio Context
  property_count: 25
  slug: graviteeio-context
layout: provider
modified: '2026-12-02'
name: Gravitee.io
nav: Providers
network: true
overview: 'Gravitee.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Management, AI Agent Management, Platform, and Open Source.


  The Gravitee.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gravitee.io''s developer surface includes support, CLI, changelog, getting-started guide, API reference, documentation, pricing, and 20 more developer resources.'
plans:
- name: Gravitee.io Plans Pricing
  plan_count: 3
  slug: graviteeio-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Gravitee.io Rate Limits
  slug: graviteeio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Gravitee.io API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: graviteeio-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 40.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 40.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graviteeio/graviteeio-2026-12-08T213145.png
security:
- kind: authentication
  name: Gravitee.io Authentication
  slug: graviteeio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Gravitee.io Domain Security
  slug: graviteeio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gravitee.io Trust Center
  slug: graviteeio-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: graviteeio
tags:
- Company
- API Management
- AI Agent Management
- Platform
- Open Source
website: https://www.gravitee.io
---
