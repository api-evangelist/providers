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
  - '{''url'': ''https://spot.io/'', ''status'': 301, ''note'': ''declared website redirects to https://www.flexera.com/ — a different registrable domain (spot.io -> flexera.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: quarter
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
    pagination_ratio: na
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
  score: 19.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Spot by NetApp Agentic Access
  operation_count: 36
  slug: spot-by-netapp-agentic-access
  summary_line: 36 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: The Audit Service API from Spot by NetApp — 3 operation(s) for audit service.
  name: Spot by NetApp Audit Service API
  slug: spot-by-netapp-audit-service-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: The Create an API Token API from Spot by NetApp — 1 operation(s) for create an api token.
  name: Spot by NetApp Create an API Token API
  slug: spot-by-netapp-create-an-api-token-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: The Elastigroup AWS API from Spot by NetApp — 6 operation(s) for elastigroup aws.
  name: Spot by NetApp Elastigroup AWS API
  slug: spot-by-netapp-elastigroup-aws-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: The Elastigroup Azure Spot VMs API from Spot by NetApp — 2 operation(s) for elastigroup azure spot vms.
  name: Spot by NetApp Elastigroup Azure Spot VMs API
  slug: spot-by-netapp-elastigroup-azure-spot-vms-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: The Elastigroup GCP API from Spot by NetApp — 2 operation(s) for elastigroup gcp.
  name: Spot by NetApp Elastigroup GCP API
  slug: spot-by-netapp-elastigroup-gcp-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: The Health Check Service API from Spot by NetApp — 1 operation(s) for health check service.
  name: Spot by NetApp Health Check Service API
  slug: spot-by-netapp-health-check-service-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: The Insights Service API from Spot by NetApp — 1 operation(s) for insights service.
  name: Spot by NetApp Insights Service API
  slug: spot-by-netapp-insights-service-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: The Notification Subscription Service API from Spot by NetApp — 1 operation(s) for notification subscription service.
  name: Spot by NetApp Notification Subscription Service API
  slug: spot-by-netapp-notification-subscription-service-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: The Ocean Automatic Rightsizing API from Spot by NetApp — 1 operation(s) for ocean automatic rightsizing.
  name: Spot by NetApp Ocean Automatic Rightsizing API
  slug: spot-by-netapp-ocean-automatic-rightsizing-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: The Ocean AWS API from Spot by NetApp — 3 operation(s) for ocean aws.
  name: Spot by NetApp Ocean AWS API
  slug: spot-by-netapp-ocean-aws-api
artifact_total: 45
collections:
- collection_type: postman
  name: Spot by NetApp Audit Service API
  slug: postman-spot-by-netapp-audit-service-api
- collection_type: postman
  name: Spot by NetApp Audit Service Create an API Token API
  slug: postman-spot-by-netapp-create-an-api-token-api
- collection_type: postman
  name: Spot by NetApp Audit Service Elastigroup AWS API
  slug: postman-spot-by-netapp-elastigroup-aws-api
- collection_type: postman
  name: Spot by NetApp Audit Service Elastigroup Azure Spot VMs API
  slug: postman-spot-by-netapp-elastigroup-azure-spot-vms-api
- collection_type: postman
  name: Spot by NetApp Audit Service Elastigroup GCP API
  slug: postman-spot-by-netapp-elastigroup-gcp-api
- collection_type: postman
  name: Spot by NetApp Audit Service Health Check Service API
  slug: postman-spot-by-netapp-health-check-service-api
- collection_type: postman
  name: Spot by NetApp Audit Service Insights Service API
  slug: postman-spot-by-netapp-insights-service-api
- collection_type: postman
  name: Spot by NetApp Audit Service Notification Subscription Service API
  slug: postman-spot-by-netapp-notification-subscription-service-api
- collection_type: postman
  name: Spot by NetApp Audit Service Ocean Automatic Rightsizing API
  slug: postman-spot-by-netapp-ocean-automatic-rightsizing-api
- collection_type: postman
  name: Spot by NetApp Audit Service Ocean AWS API
  slug: postman-spot-by-netapp-ocean-aws-api
- collection_type: open
  name: Spot by NetApp Audit Service API
  slug: open-spot-by-netapp-audit-service-api
- collection_type: open
  name: Spot by NetApp Audit Service Create an API Token API
  slug: open-spot-by-netapp-create-an-api-token-api
- collection_type: open
  name: Spot by NetApp Audit Service Elastigroup AWS API
  slug: open-spot-by-netapp-elastigroup-aws-api
- collection_type: open
  name: Spot by NetApp Audit Service Elastigroup Azure Spot VMs API
  slug: open-spot-by-netapp-elastigroup-azure-spot-vms-api
- collection_type: open
  name: Spot by NetApp Audit Service Elastigroup GCP API
  slug: open-spot-by-netapp-elastigroup-gcp-api
- collection_type: open
  name: Spot by NetApp Audit Service Health Check Service API
  slug: open-spot-by-netapp-health-check-service-api
- collection_type: open
  name: Spot by NetApp Audit Service Insights Service API
  slug: open-spot-by-netapp-insights-service-api
- collection_type: open
  name: Spot by NetApp Audit Service Notification Subscription Service API
  slug: open-spot-by-netapp-notification-subscription-service-api
- collection_type: open
  name: Spot by NetApp Audit Service Ocean Automatic Rightsizing API
  slug: open-spot-by-netapp-ocean-automatic-rightsizing-api
- collection_type: open
  name: Spot by NetApp Audit Service Ocean AWS API
  slug: open-spot-by-netapp-ocean-aws-api
- collection_type: open
  name: Spot by NetApp API
  slug: open-spot-by-netapp
common:
- group: commercial
  href: https://artifacts.apis.io/spot-by-netapp/plans/spot-by-netapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spot-by-netapp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spot-by-netapp/rate-limits/spot-by-netapp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spot-by-netapp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spot-by-netapp/finops/spot-by-netapp-finops.yml
  title: ''
  type: FinOps
  url: finops/spot-by-netapp-finops.yml
- group: other
  href: https://artifacts.apis.io/spot-by-netapp/capabilities/spot-by-netapp-capability-edges.yml
  title: Spot by NetApp Business Capability Map
  type: CapabilityMap
  url: capabilities/spot-by-netapp-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spot-by-netapp/overview
- group: agent
  href: https://artifacts.apis.io/spot-by-netapp/agentic-access/spot-by-netapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spot-by-netapp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spot-by-netapp/security/spot-by-netapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spot-by-netapp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spot-by-netapp/authentication/spot-by-netapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spot-by-netapp-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spothq
- group: company
  title: ''
  type: Website
  url: https://spot.io/
- group: start
  title: ''
  type: Portal
  url: https://docs.spot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spot.io/
- group: docs
  title: ''
  type: Reference
  url: https://docs.spot.io/api/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/spotinst
- group: build
  title: ''
  type: SDKs
  url: https://github.com/spotinst/spotinst-sdk-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/spotinst/spotinst-sdk-java
- group: build
  title: ''
  type: SDKs
  url: https://github.com/spotinst/spotinst-sdk-nodejs
- group: build
  title: ''
  type: SDKs
  url: https://github.com/spotinst/spotinst-sdk-python
- group: other
  title: ''
  type: Terraform
  url: https://github.com/spotinst/terraform-provider-spotinst
- group: other
  title: ''
  type: Helm
  url: https://github.com/spotinst/spotinst-kubernetes-helm-charts
- group: build
  title: ''
  type: CLI
  url: https://github.com/spotinst/spotctl
- group: start
  title: ''
  type: Console
  url: https://console.spotinst.com/
- group: start
  title: ''
  type: Login
  url: https://console.spotinst.com/
- group: company
  title: ''
  type: Blog
  url: https://www.flexera.com/blog/finops/feed/
created: '2026-03-27'
description: Spot by NetApp (formerly Spot by Flexera, originally Spotinst) is a cloud infrastructure optimization platform providing automated cost optimization, scaling, and intelligent management for cloud workloads across AWS, Azure, and GCP. The Spot platform includes Elastigroup for intelligent auto-scaling using Spot instances, Ocean for Kubernetes and container cost optimization, Stateful Nodes for stateful workloads, EMR Scaler for Hadoop workloads, and Ocean CD for progressive delivery. The platform delivers FinOps capabilities including rightsizing recommendations, cost analysis, and cloud spend visibility.
examples:
- key_count: 4
  name: Spot Create Elastigroup Example
  slug: spot-create-elastigroup-example
- key_count: 4
  name: Spot Get Cost Summary Example
  slug: spot-get-cost-summary-example
finops:
- has_sources: false
  method: generated
  name: Spot by NetApp Finops
  primary_unit: request
  service_category: API
  slug: spot-by-netapp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spot-by-netapp.png
json_schemas:
- name: Spot Elastigroup
  property_count: 9
  slug: spot-elastigroup
- name: Spot Ocean Cluster
  property_count: 10
  slug: spot-ocean-cluster
json_structures:
- name: Spot by NetApp Structure
  property_count: 0
  slug: spot-by-netapp-structure
jsonld:
- class_count: 39
  name: Spot By Netapp Context
  property_count: 3
  slug: spot-by-netapp-context
layout: provider
modified: '2026-05-19'
name: Spot by NetApp
nav: Providers
network: true
overview: 'Spot by NetApp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Audit Service API, Create an API Token API, Elastigroup AWS API, and 7 more. Tagged areas include Cloud Optimization, FinOps, Kubernetes, Amazon Web Services, and Microsoft Azure.


  The Spot by NetApp catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spot by NetApp''s developer surface includes authentication, developer portal, documentation, GitHub presence, CLI, developer console, engineering blog, and 17 more developer resources.'
plans:
- name: Spot by NetApp Plans Pricing
  plan_count: 3
  slug: spot-by-netapp-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Spot by NetApp Rate Limits
  slug: spot-by-netapp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spot by NetApp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spot-by-netapp-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Spot by NetApp API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 5
  slug: spot-by-netapp-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.94
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 61.6
    developer_ergonomics: 77.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spot-by-netapp/spot-by-netapp-2026-06-20T194351.png
security:
- kind: authentication
  name: Spot by NetApp Authentication
  slug: spot-by-netapp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spot by NetApp Domain Security
  slug: spot-by-netapp-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: spot-by-netapp
tags:
- Cloud Optimization
- FinOps
- Kubernetes
- Amazon Web Services
- Microsoft Azure
- GCP
- Cost Optimization
- Auto-Scaling
website: https://spot.io/
---
