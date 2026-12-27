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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Jetic Agentic Access
  operation_count: 22
  slug: jetic-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 1
apis:
- baseURL: https://app.us1.jetic.io/api/v1
  baseurl_source: spec
  description: Manage OpenAPI specifications via the API Builder
  name: Jetic API Specifications API
  slug: jetic-api-specifications-api
- baseURL: https://app.us1.jetic.io/api/v1
  baseurl_source: spec
  description: Manage connected Kubernetes clusters
  name: Jetic Clusters API
  slug: jetic-clusters-api
- baseURL: https://app.us1.jetic.io/api/v1
  baseurl_source: spec
  description: Deploy and manage integration deployments on Kubernetes
  name: Jetic Deployments API
  slug: jetic-deployments-api
- baseURL: https://app.us1.jetic.io/api/v1
  baseurl_source: spec
  description: Manage integration projects and routes
  name: Jetic Integrations API
  slug: jetic-integrations-api
- baseURL: https://app.us1.jetic.io/api/v1
  baseurl_source: spec
  description: Monitor integration status, logs, and metrics
  name: Jetic Monitoring API
  slug: jetic-monitoring-api
artifact_total: 57
collections:
- collection_type: open
  name: Jetic Platform API Specifications API
  slug: open-jetic-api-specifications-api
- collection_type: open
  name: Jetic Platform API Specifications Clusters API
  slug: open-jetic-clusters-api
- collection_type: open
  name: Jetic Platform API Specifications Deployments API
  slug: open-jetic-deployments-api
- collection_type: open
  name: Jetic Platform API Specifications Integrations API
  slug: open-jetic-integrations-api
- collection_type: open
  name: Jetic Platform API Specifications Monitoring API
  slug: open-jetic-monitoring-api
- collection_type: open
  name: Jetic Platform API
  slug: open-jetic-platform
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/jetic/overview
- group: commercial
  href: https://artifacts.apis.io/jetic/plans/jetic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jetic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jetic/rate-limits/jetic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jetic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jetic/finops/jetic-finops.yml
  title: ''
  type: FinOps
  url: finops/jetic-finops.yml
- group: other
  href: https://artifacts.apis.io/jetic/capabilities/jetic-capability-edges.yml
  title: Jetic Business Capability Map
  type: CapabilityMap
  url: capabilities/jetic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jetic/agentic-access/jetic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jetic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jetic/security/jetic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jetic/authentication/jetic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jetic-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jetic-io
- group: docs
  title: Jetic Platform Overview | Jetic Platform
  type: Documentation
  url: https://docs.jetic.io/docs
- group: start
  title: Quickstart | Jetic Platform
  type: GettingStarted
  url: https://docs.jetic.io/docs/installationguide/quickstart/
- group: docs
  title: Jetic Platform Overview | Jetic Platform
  type: Documentation
  url: https://docs.jetic.io/docs
- group: commercial
  title: Legal Page
  type: TermsOfService
  url: https://jetic.io/legal
- group: company
  title: Blog
  type: Blog
  url: https://jetic.io/blog
- group: start
  title: Log In | jetic platform
  type: Login
  url: https://app.us1.jetic.io/login
- group: start
  title: Sign Up | jetic platform
  type: Signup
  url: https://app.us1.jetic.io/registration
- group: company
  title: Jetic - Cloud-native Integration Platform
  type: Website
  url: https://jetic.io/
- group: commercial
  href: https://artifacts.apis.io/jetic/terms/jetic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jetic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jetic/eligibility/jetic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jetic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jetic/data-license/jetic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jetic-data-license.yml
created: '2025-06-10T00:00:00.000Z'
description: Jetic is the first and only cloud-native API & Integration Platform based on Apache Camel. An iPaaS solution for avoiding costly vendor lock-ins and regaining command of your development - without any drawbacks.
features:
- name: Monitor Cluster Status
- name: Integrated with Git
- name: Host on any Kubernetes
- name: Build Integrations
- name: Deploy Integrations
- name: Manage INtegrations
- name: Monitor Cluster Status
- name: Integrated with Git
- name: Host on any Kubernetes
- name: Native Apache Camel Integration
- name: Automatic structure detection
- name: Visual Mapping
- name: Multi-source document support
- name: Professional Services
- name: Data-as-a-service
- name: Generate OpenAPI
- name: Transform Data
- name: Data Formats
- name: Integration Monitoring
- name: Integration Releases
- name: Data Visualization
- name: Kubernetes Deployment
- name: Code Generation
- name: Cluster monitoring
- name: Message Broker
- name: Shared Cluster
finops:
- has_sources: false
  method: generated
  name: Jetic Finops
  primary_unit: request
  service_category: API
  slug: jetic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jetic.png
json_schemas:
- name: Jetic API Specification
  property_count: 9
  slug: api-specification
- name: Jetic Cluster
  property_count: 8
  slug: cluster
- name: Jetic Deployment
  property_count: 10
  slug: deployment
- name: Jetic Integration
  property_count: 8
  slug: integration
- name: Jetic Route
  property_count: 5
  slug: route
jsonld:
- class_count: 0
  name: Jetic Context
  property_count: 5
  slug: jetic-context
layout: provider
modified: '2026-05-19'
name: Jetic
nav: Providers
network: true
overview: 'Jetic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including API Specifications API, Clusters API, Deployments API, and 2 more. Tagged areas include Apache Camel, Integration, iPaaS, and Pro-Code-API-Composition.


  The Jetic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jetic''s developer surface includes authentication, documentation, getting-started guide, engineering blog, signup flow, and 15 more developer resources.'
plans:
- name: Jetic Plans Pricing
  plan_count: 3
  slug: jetic-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Jetic Rate Limits
  slug: jetic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Jetic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: jetic-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 72.5
    developer_ergonomics: 36.0
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jetic/jetic-2026-06-20T183725.png
security:
- kind: authentication
  name: Jetic Authentication
  slug: jetic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jetic Domain Security
  slug: jetic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jetic
tags:
- Apache Camel
- Integration
- iPaaS
- Pro-Code-API-Composition
use_cases:
- name: Real-time Integration
- name: API Build & Design
- name: Serverless iPaaS
- name: Data Mapping
- name: Streaming and Events
- name: Data Lakes
- name: Data Governance
website: https://jetic.io/
---
