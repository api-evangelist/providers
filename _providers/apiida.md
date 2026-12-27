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
    error_semantics: derived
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
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: APIIDA Agentic Access
  operation_count: 16
  slug: apiida-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 2
apis:
- baseURL: https://api.apiida.com
  baseurl_source: declared
  description: Alarm configuration and management
  name: APIIDA Alarms API
  slug: apiida-alarms-api
- baseURL: https://api.apiida.com
  baseurl_source: declared
  description: Gateway registration and management operations
  name: APIIDA Gateways API
  slug: apiida-gateways-api
- baseURL: https://api.apiida.com
  baseurl_source: declared
  description: Metrics and monitoring operations
  name: APIIDA Monitoring API
  slug: apiida-monitoring-api
- baseURL: https://api.apiida.com
  baseurl_source: declared
  description: API version management
  name: APIIDA Versions API
  slug: apiida-versions-api
- baseURL: https://api.apiida.com
  baseurl_source: declared
  description: The Apis API from APIIDA — 1 operation(s) for apis.
  name: APIIDA APIS API
  slug: apiida-apis-api
- baseURL: https://api.apiida.com
  baseurl_source: declared
  description: Gateway deployment operations
  name: APIIDA Deployments API
  slug: apiida-deployments-api
artifact_total: 49
collections:
- collection_type: open
  name: APIIDA API Control Plane Alarms API
  slug: open-apiida-alarms-api
- collection_type: open
  name: APIIDA API Control Plane
  slug: open-apiida-api-control-plane
- collection_type: open
  name: APIIDA API Gateway Manager
  slug: open-apiida-api-gateway-manager
- collection_type: open
  name: APIIDA API Control Plane Alarms Apis API
  slug: open-apiida-apis-api
- collection_type: open
  name: APIIDA API Control Plane Alarms Deployments API
  slug: open-apiida-deployments-api
- collection_type: open
  name: APIIDA API Control Plane Alarms Gateways API
  slug: open-apiida-gateways-api
- collection_type: open
  name: APIIDA API Control Plane Alarms Monitoring API
  slug: open-apiida-monitoring-api
- collection_type: open
  name: APIIDA API Control Plane Alarms Versions API
  slug: open-apiida-versions-api
common:
- group: design
  href: https://artifacts.apis.io/apiida/rules/apiida-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/apiida-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apiida/rules/apiida-rules.yml
  title: ''
  type: Spectral
  url: rules/apiida-rules.yml
- group: design
  href: https://artifacts.apis.io/apiida/rules/apiida-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/apiida-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apiida/vocabulary/apiida-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apiida-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apiida/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apiida/data-model/apiida-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apiida-data-model.yml
- group: design
  href: https://artifacts.apis.io/apiida/errors/apiida-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiida-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiida/conformance/apiida-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiida-conformance.yml
- group: auth
  href: https://artifacts.apis.io/apiida/well-known/apiida-apiida-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apiida-apiida-security.txt
- group: auth
  href: https://artifacts.apis.io/apiida/well-known/apiida-api-atlassian-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apiida-api-atlassian-net-security.txt
- group: agent
  href: https://artifacts.apis.io/apiida/well-known/apiida-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiida-well-known.yml
- group: other
  href: https://artifacts.apis.io/apiida/hosts/apiida-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiida-hosts.yml
- group: other
  href: https://artifacts.apis.io/apiida/vendors/apiida-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiida-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/apiida/plans/apiida-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apiida-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apiida/rate-limits/apiida-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apiida-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apiida/finops/apiida-finops.yml
  title: ''
  type: FinOps
  url: finops/apiida-finops.yml
- group: other
  href: https://artifacts.apis.io/apiida/capabilities/apiida-capability-edges.yml
  title: APIIDA Business Capability Map
  type: CapabilityMap
  url: capabilities/apiida-capability-edges.yml
- group: other
  title: Boomi
  type: ParentCompany
  url: https://boomi.com/
- group: agent
  href: https://artifacts.apis.io/apiida/agentic-access/apiida-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apiida-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apiida/security/apiida-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiida-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apiida/authentication/apiida-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiida-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apiida
- group: company
  title: ''
  type: Website
  url: https://apiida.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apiida.atlassian.net/wiki/spaces/AAGM
- group: operate
  title: ''
  type: Support
  url: https://apiida.com/support/?lang=en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apiida
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.apiida.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-08'
description: APIIDA provides market-leading solutions for multi-vendor, cross-platform federated API management. The APIIDA API Control Plane enables enterprises to discover, govern, and provision APIs from a central location, while the API Gateway Manager automates API operations for Broadcom Layer7 environments with comprehensive deployment, migration, monitoring, and alarming capabilities.
examples:
- key_count: 5
  name: APIIDA Api Example
  slug: apiida-api-example
- key_count: 5
  name: APIIDA Deployment Example
  slug: apiida-deployment-example
- key_count: 5
  name: APIIDA Gateway Example
  slug: apiida-gateway-example
features:
- description: Centrally discover, govern, and provision APIs across multiple API gateway vendors from a single control plane.
  name: Federated API Control Plane
- description: Manage APIs across heterogeneous gateway environments including Broadcom Layer7, AWS API Gateway, Azure APIM, and others.
  name: Multi-Gateway Support
- description: Automate API deployments and migrations across gateway instances with version management and rollback.
  name: API Deployment Automation
- description: Collect gateway metrics and configure alarms for proactive API operations management.
  name: Monitoring and Alarming
- description: Validate API proxy specifications before deployment to ensure compatibility and standards compliance.
  name: Proxy Specification Validation
finops:
- has_sources: false
  method: generated
  name: APIIDA Finops
  primary_unit: request
  service_category: API
  slug: apiida-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apiida.png
json_schemas:
- name: APIIDA API
  property_count: 8
  slug: apiida-api
- name: DeploymentRequest
  property_count: 3
  slug: apiida-deployment-request
- name: Deployment
  property_count: 7
  slug: apiida-deployment
- name: APIIDA Deployment
  property_count: 7
  slug: apiida-deployment
- name: APIIDA Gateway
  property_count: 10
  slug: apiida-gateway
json_structures:
- name: APIIDA Api Structure
  property_count: 8
  slug: apiida-api-structure
- name: APIIDA Deployment Structure
  property_count: 7
  slug: apiida-deployment-structure
- name: APIIDA Gateway Structure
  property_count: 10
  slug: apiida-gateway-structure
jsonld:
- class_count: 25
  name: Apiida Context
  property_count: 5
  slug: apiida-context
layout: provider
modified: '2026-05-19'
name: APIIDA
nav: Providers
network: true
overview: 'APIIDA publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Alarms API, Gateways API, Monitoring API, and 3 more. Tagged areas include API Gateway, API Management, Federated API Management, Governance, and Layer-7.


  The APIIDA catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  APIIDA''s developer surface includes authentication, documentation, support, and 23 more developer resources.'
plans:
- name: APIIDA Plans Pricing
  plan_count: 3
  slug: apiida-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: APIIDA Rate Limits
  slug: apiida-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: APIIDA — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apiida-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: APIIDA API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: apiida-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: APIIDA API Rules
  rule_count: 16
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 11
  slug: apiida-spectral-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.47
  coverage:
    artifact_dirs: 30
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 73.4
    developer_ergonomics: 25.0
    discoverability: 76.8
    operational_transparency: 21.4
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apiida/apiida-2026-06-20T172240.png
security:
- kind: authentication
  name: APIIDA Authentication
  slug: apiida-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: APIIDA Domain Security
  slug: apiida-domain-security
  summary_line: DNSSEC · DMARC
skill_count: 2
skills:
- name: apiida-alarms-create
  slug: apiida-alarms-create
  url: https://artifacts.apis.io/apiida/skills/apiida-alarms-create.md
- name: apiida-create-version-and-upload-spec
  slug: apiida-create-version-and-upload-spec
  url: https://artifacts.apis.io/apiida/skills/apiida-create-version-and-upload-spec.md
slug: apiida
solutions:
- description: Central API management and governance for multi-vendor API gateway environments.
  name: API Control Plane
- description: Automated operations management for Broadcom Layer7 API gateway environments.
  name: API Gateway Manager
- description: Custom licensing with dedicated support for large-scale federated API management deployments.
  name: Enterprise
tags:
- API Gateway
- API Management
- Federated API Management
- Governance
- Layer-7
use_cases:
- description: Govern APIs across multiple teams and gateway technologies from a centralized control plane.
  name: Enterprise API Governance
- description: Migrate APIs between gateway vendors with automated tooling and compatibility validation.
  name: Gateway Migration
- description: Automate routine Broadcom Layer7 gateway operations including deployments, monitoring, and alarming.
  name: Layer7 Operations Automation
- description: Unify API management operations across heterogeneous gateway infrastructure.
  name: Multi-Vendor API Management
website: https://apiida.com/
---
