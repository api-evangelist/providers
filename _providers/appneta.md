---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: RESTful API for AppNeta Performance Manager, covering monitoring policies and policy groups, web paths, web applications (locations, targets, user flows), monitoring points, alarm connectors (v4), and
  name: AppNeta Performance Manager API
  slug: appneta-performance-manager-api
- description: Token-authenticated REST API for the AppNeta SaaS platform. v4 (Intelligent Alarms) and v3 (Classic) expose monitoring data, monitoring policies, Monitoring Point provisioning, web-application and net
  name: AppNeta REST API
  slug: appneta-rest-api
- baseURL: https://<application-cluster>.pm.appneta.com
  baseurl_source: declared
  description: 'AppNeta API as documented publicly: 85 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: AppNeta API
  slug: appneta-api
artifact_total: 17
asyncapis:
- description: ''
  name: Appneta Event Integration Webhooks
  slug: appneta-event-integration-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/appneta/finops/appneta-finops.yml
  title: ''
  type: FinOps
  url: finops/appneta-finops.yml
- group: design
  href: https://artifacts.apis.io/appneta/rules/appneta-rules.yml
  title: ''
  type: Spectral
  url: rules/appneta-rules.yml
- group: design
  href: https://artifacts.apis.io/appneta/json-ld/appneta-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appneta-context.jsonld
- group: design
  href: https://artifacts.apis.io/appneta/vocabulary/appneta-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appneta-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/appneta/data-model/appneta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appneta-data-model.yml
- group: design
  href: https://artifacts.apis.io/appneta/conformance/appneta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appneta-conformance.yml
- group: other
  href: https://artifacts.apis.io/appneta/hosts/appneta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appneta-hosts.yml
- group: build
  href: https://artifacts.apis.io/appneta/integrations/appneta-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/appneta-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/appneta/vendors/appneta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appneta-vendors.yml
- group: build
  href: https://artifacts.apis.io/appneta/packages/appneta-packages.yml
  title: ''
  type: SDKs
  url: packages/appneta-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://www.broadcom.com/company/news
- group: other
  title: Broadcom
  type: ParentCompany
  url: https://apis.io/providers/broadcom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://techdocs.broadcom.com/us/en/ca-enterprise-software/it-operations-management/appneta/GA.html
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.broadcom.com/us/en/ca-enterprise-software/it-operations-management/appneta/GA/integrate/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://techdocs.broadcom.com/us/en/ca-enterprise-software/it-operations-management/appneta/GA/integrate/api/api-v4.html
- group: auth
  href: https://artifacts.apis.io/appneta/authentication/appneta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appneta-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://support.broadcom.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appneta
- group: build
  href: https://artifacts.apis.io/appneta/packages/appneta-packages.yml
  title: ''
  type: Packages
  url: packages/appneta-packages.yml
- group: auth
  href: https://artifacts.apis.io/appneta/security/appneta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appneta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.appneta.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://techdocs.broadcom.com/appneta
- group: other
  title: Tracelytics
  type: Subsidiary
  url: https://apis.io/providers/tracelytics/
- group: start
  title: ''
  type: GettingStarted
  url: https://techdocs.broadcom.com/us/en/ca-enterprise-software/it-operations-management/appneta/GA/getting-started.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.broadcom.com/company/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.broadcom.com/company/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.broadcom.com/services/appneta
- group: design
  href: https://artifacts.apis.io/appneta/lifecycle/appneta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appneta-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/appneta/changelog/appneta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appneta-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://techdocs.broadcom.com/us/en/ca-enterprise-software/it-operations-management/appneta/GA/integrate/api/api-v3.html#title-appneta-api_api-changes
- group: design
  href: https://artifacts.apis.io/appneta/errors/appneta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appneta-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/appneta/rate-limits/appneta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appneta-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/appneta/conventions/appneta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appneta-conventions.yml
- group: design
  href: https://artifacts.apis.io/appneta/components/appneta-components.yml
  title: ''
  type: Components
  url: components/appneta-components.yml
- group: design
  href: https://artifacts.apis.io/appneta/asyncapi/appneta-event-integration-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/appneta-event-integration-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/appneta/plans/appneta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appneta-plans-pricing.yml
created: '2026-07-17'
description: AppNeta is a network performance monitoring (NPM) platform for the distributed, cloud-connected enterprise, now delivered as a Broadcom product under its IT Operations Management / Network Management portfolio. AppNeta Performance Manager continuously measures network paths, delivery quality, usage, and end-user application experience across SaaS, cloud, and internet paths using a combination of active (synthetic) and passive monitoring from distributed monitoring points. It exposes a RESTful API (v3 for AppNeta Classic and v4 for AppNeta with Intelligent Alarms) for programmatic access to monitoring policies, web paths, web applications, alarm connectors, and event/observer integrations, authenticated with API access tokens. As of February 2026 the API interface and documentation were upgraded from Swagger to OpenAPI 3.0. AppNeta was originally an independent, Battery Ventures-backed company before joining Broadcom.
finops:
- has_sources: true
  method: derived
  name: AppNeta Finops
  primary_unit: ''
  service_category: ''
  slug: appneta-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/appneta.png
json_schemas:
- name: GetV3ObserverResponse
  property_count: 10
  slug: appneta-get-v3-observer-response
- name: PostInterfaceRequest
  property_count: 16
  slug: appneta-post-interface-request
- name: PostV3ObserverRequest
  property_count: 9
  slug: appneta-post-v3-observer-request
- name: PostV3ObserverResponse
  property_count: 10
  slug: appneta-post-v3-observer-response
- name: PutAccessControlAclRequest
  property_count: 8
  slug: appneta-put-access-control-acl-request
- name: PutV4ConnectorAlarmIdRequest
  property_count: 7
  slug: appneta-put-v4-connector-alarm-id-request
jsonld:
- class_count: 35
  name: Appneta Context
  property_count: 47
  slug: appneta-context
layout: provider
modified: '2026-10-06'
name: AppNeta
nav: Providers
network: true
overview: 'AppNeta is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Network Monitoring, Network Performance Monitoring, Observability, and Application Performance Monitoring.


  The AppNeta catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AppNeta''s developer surface includes engineering blog, documentation, API reference, authentication, support, getting-started guide, changelog, and 29 more developer resources.'
plans:
- name: AppNeta Plans Pricing
  plan_count: 0
  slug: appneta-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 10
  name: AppNeta Rate Limits
  slug: appneta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: AppNeta API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 4
  slug: appneta-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 43.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.51
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 62.8
    discoverability: 71.4
    operational_transparency: 69.0
  previous_composite: 44.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appneta/appneta-2026-07-25T200818.png
security:
- kind: authentication
  name: AppNeta Authentication
  slug: appneta-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AppNeta Domain Security
  slug: appneta-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: appneta
tags:
- Company
- Network Monitoring
- Network Performance Monitoring
- Observability
- Application Performance Monitoring
- Synthetic Monitoring
- Monitoring
- Broadcom
website: https://www.appneta.com/
---
