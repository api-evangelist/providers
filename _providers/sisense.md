---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Sisense Agentic Access
  operation_count: 17
  slug: sisense-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 1
apis:
- description: The Sisense REST API v2 provides access to Datamodels (the v2 replacement for Elasticubes), builds, and advanced data model management capabilities including schema management, field configuration, an
  name: Sisense REST API v2
  slug: rest-api-v2
- description: The Sisense User and Role Management API (RBAC) enables administrators to manage users, roles, and permissions programmatically. Available on select plans through contact with Customer Success Manager
  name: Sisense User and Role Management API
  slug: user-role-management-api
- baseURL: https://your-sisense-host/api/v1
  baseurl_source: declared
  description: Login and token management
  name: Sisense Authentication API
  slug: sisense-authentication-api
- baseURL: https://your-sisense-host/api/v1
  baseurl_source: declared
  description: Create, read, update, and manage dashboards
  name: Sisense Dashboards API
  slug: sisense-dashboards-api
- baseURL: https://your-sisense-host/api/v1
  baseurl_source: declared
  description: Configure row-level data security rules
  name: Sisense Data Security API
  slug: sisense-data-security-api
- baseURL: https://your-sisense-host/api/v1
  baseurl_source: declared
  description: Manage Elasticube data models and builds
  name: Sisense Elasticubes API
  slug: sisense-elasticubes-api
- baseURL: https://your-sisense-host/api/v1
  baseurl_source: declared
  description: Manage user groups for access control
  name: Sisense Groups API
  slug: sisense-groups-api
- baseURL: https://your-sisense-host/api/v1
  baseurl_source: declared
  description: Manage Sisense users and user settings
  name: Sisense Users API
  slug: sisense-users-api
artifact_total: 37
collections:
- collection_type: postman
  name: Sisense REST Authentication API
  slug: postman-sisense-authentication-api
- collection_type: postman
  name: Sisense REST Authentication Dashboards API
  slug: postman-sisense-dashboards-api
- collection_type: postman
  name: Sisense REST Authentication Data Security API
  slug: postman-sisense-data-security-api
- collection_type: postman
  name: Sisense REST Authentication Elasticubes API
  slug: postman-sisense-elasticubes-api
- collection_type: postman
  name: Sisense REST Authentication Groups API
  slug: postman-sisense-groups-api
- collection_type: postman
  name: Sisense REST Authentication Users API
  slug: postman-sisense-users-api
- collection_type: open
  name: Sisense REST Authentication API
  slug: open-sisense-authentication-api
- collection_type: open
  name: Sisense REST Authentication Dashboards API
  slug: open-sisense-dashboards-api
- collection_type: open
  name: Sisense REST Authentication Data Security API
  slug: open-sisense-data-security-api
- collection_type: open
  name: Sisense REST Authentication Elasticubes API
  slug: open-sisense-elasticubes-api
- collection_type: open
  name: Sisense REST Authentication Groups API
  slug: open-sisense-groups-api
- collection_type: open
  name: Sisense REST API
  slug: open-sisense-rest-api
- collection_type: open
  name: Sisense REST Authentication Users API
  slug: open-sisense-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/sisense/plans/sisense-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sisense-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sisense/rate-limits/sisense-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sisense-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sisense/finops/sisense-finops.yml
  title: ''
  type: FinOps
  url: finops/sisense-finops.yml
- group: other
  href: https://artifacts.apis.io/sisense/capabilities/sisense-capability-edges.yml
  title: Sisense Business Capability Map
  type: CapabilityMap
  url: capabilities/sisense-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sisense/overview
- group: agent
  href: https://artifacts.apis.io/sisense/agentic-access/sisense-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sisense-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sisense/security/sisense-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sisense-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sisense/security/sisense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sisense-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sisense/authentication/sisense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sisense-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sisense
- group: company
  title: ''
  type: Website
  url: https://www.sisense.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sisense.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sisense.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sisense.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.sisense.com/blog/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sisense
- group: operate
  title: ''
  type: Community
  url: https://community.sisense.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sisense.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sisense.com/legal/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://support.sisense.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.sisense.com/marketplace/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.sisense.com/llms.txt
created: '2025-01-08'
description: Sisense is a business intelligence and analytics platform that enables organizations to build and embed analytics into applications and workflows. It provides REST APIs for managing dashboards, data models (Elasticubes and live models), users, groups, data security rules, and builds. The platform supports both extract-based and live data model architectures with comprehensive programmatic administration capabilities.
examples:
- key_count: 4
  name: Sisense Create User Example
  slug: sisense-create-user-example
- key_count: 4
  name: Sisense List Dashboards Example
  slug: sisense-list-dashboards-example
finops:
- has_sources: true
  method: derived
  name: Sisense Finops
  primary_unit: ''
  service_category: ''
  slug: sisense-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sisense.png
json_schemas:
- name: Sisense Dashboard
  property_count: 9
  slug: sisense-dashboard
- name: Sisense User
  property_count: 10
  slug: sisense-user
json_structures:
- name: Sisense Dashboard Structure
  property_count: 0
  slug: sisense-dashboard-structure
jsonld:
- class_count: 19
  name: Sisense Context
  property_count: 6
  slug: sisense-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sisense.com over HTTP.
  name: Sisense MCP Server
  slug: sisense
modified: '2026-05-19'
name: Sisense
nav: Providers
network: true
overview: 'Sisense publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Dashboards API, Data Security API, and 5 more. Tagged areas include Analytics, Business Intelligence, Dashboards, Data Models, and Embedded Analytics.


  The Sisense catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sisense''s developer surface includes authentication, documentation, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: Sisense Plans Pricing
  plan_count: 2
  slug: sisense-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Sisense Rate Limits
  slug: sisense-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sisense — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sisense-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: Sisense API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 4
  slug: sisense-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.68
  coverage:
    artifact_dirs: 29
    catalog_earned: 58.3
    catalog_earned_first_party: 8.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 63.4
    developer_ergonomics: 36.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sisense/sisense-2026-06-20T193954.png
security:
- kind: authentication
  name: Sisense Authentication
  slug: sisense-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sisense Domain Security
  slug: sisense-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Sisense Trust Center
  slug: sisense-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: sisense
tags:
- Analytics
- Business Intelligence
- Dashboards
- Data Models
- Embedded Analytics
website: https://www.sisense.com/
---
