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
  - '{''url'': ''https://www.trelica.com'', ''status'': 301, ''note'': ''declared website redirects to https://1password.com/product/saas-manager — a different registrable domain (trelica.com -> 1password.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Trelica Agentic Access
  operation_count: 13
  slug: trelica-agentic-access
  summary_line: 13 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.trelica.com/api
  baseurl_source: declared
  description: Manage users associated with specific applications
  name: Trelica Application Users API
  slug: trelica-application-users-api
- baseURL: https://app.trelica.com/api
  baseurl_source: declared
  description: Manage and query SaaS applications in the Trelica catalog
  name: Trelica Applications API
  slug: trelica-applications-api
- baseURL: https://app.trelica.com/api
  baseurl_source: declared
  description: Manage software and hardware assets
  name: Trelica Assets API
  slug: trelica-assets-api
- baseURL: https://app.trelica.com/api
  baseurl_source: declared
  description: Access audit trail of changes and events
  name: Trelica Audit Log API
  slug: trelica-audit-log-api
- baseURL: https://app.trelica.com/api
  baseurl_source: declared
  description: Manage software contracts and renewals
  name: Trelica Contracts API
  slug: trelica-contracts-api
- baseURL: https://app.trelica.com/api
  baseurl_source: declared
  description: Manage people/employees within the organization
  name: Trelica People API
  slug: trelica-people-api
- baseURL: https://app.trelica.com/api
  baseurl_source: declared
  description: User provisioning via SCIM 2.0 protocol
  name: Trelica Users (SCIM) API
  slug: trelica-users-scim-api
- baseURL: https://app.trelica.com/api
  baseurl_source: declared
  description: Manage automation workflows
  name: Trelica Workflows API
  slug: trelica-workflows-api
artifact_total: 33
collections:
- collection_type: open
  name: Trelica REST Application Users API
  slug: open-trelica-application-users-api
- collection_type: open
  name: Trelica REST Application Users Applications API
  slug: open-trelica-applications-api
- collection_type: open
  name: Trelica REST Application Users Assets API
  slug: open-trelica-assets-api
- collection_type: open
  name: Trelica REST Application Users Audit Log API
  slug: open-trelica-audit-log-api
- collection_type: open
  name: Trelica REST Application Users Contracts API
  slug: open-trelica-contracts-api
- collection_type: open
  name: Trelica REST Application Users People API
  slug: open-trelica-people-api
- collection_type: open
  name: Trelica REST API
  slug: open-trelica-rest-api
- collection_type: open
  name: Trelica REST Application Users Users (SCIM) API
  slug: open-trelica-users-scim-api
- collection_type: open
  name: Trelica REST Application Users Workflows API
  slug: open-trelica-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/trelica/plans/trelica-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trelica-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trelica/rate-limits/trelica-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trelica-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trelica/finops/trelica-finops.yml
  title: ''
  type: FinOps
  url: finops/trelica-finops.yml
- group: other
  href: https://artifacts.apis.io/trelica/capabilities/trelica-capability-edges.yml
  title: Trelica Business Capability Map
  type: CapabilityMap
  url: capabilities/trelica-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/trelica/trelica-api-sdk/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/trelica/trelica-api-sdk/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/trelica/agentic-access/trelica-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trelica-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trelica/security/trelica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trelica-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trelica/authentication/trelica-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trelica-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trelica/scopes/trelica-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trelica-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trelica
- group: company
  title: ''
  type: Website
  url: https://www.trelica.com
- group: docs
  title: ''
  type: Documentation
  url: https://trelica.gitbook.io/trelica-api
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.trelica.com/hc/en-us/sections/7739034184093-API
- group: auth
  title: ''
  type: Authentication
  url: https://help.trelica.com/hc/en-us/articles/7739283478941-Trelica-API
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trelica
- group: build
  title: ''
  type: SDKs
  url: https://github.com/trelica/trelica-api-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/trelica/node
- group: build
  title: ''
  type: SDKs
  url: https://github.com/trelica/powershell
- group: docs
  href: https://artifacts.apis.io/trelica/json-schema/trelica-application-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/trelica-application-schema.json
- group: docs
  href: https://artifacts.apis.io/trelica/json-schema/trelica-person-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/trelica-person-schema.json
- group: docs
  href: https://artifacts.apis.io/trelica/json-schema/trelica-contract-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/trelica-contract-schema.json
- group: design
  href: https://artifacts.apis.io/trelica/json-structure/trelica-application-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/trelica-application-structure.json
- group: design
  href: https://artifacts.apis.io/trelica/json-ld/trelica-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trelica-context.jsonld
- group: design
  href: https://artifacts.apis.io/trelica/rules/trelica-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/trelica-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/trelica/vocabulary/trelica-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trelica-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/trelica/terms/trelica-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trelica-terms-of-service.yml
created: '2026-03-27'
description: Trelica is a SaaS management platform (now part of 1Password SaaS Manager) providing application discovery, license optimization, contract management, and workflow automation for IT teams. The platform offers a REST API covering applications, users, people, contracts, workflows, assets, and audit logs with OAuth 2.0 authentication using Client Credentials and Authorization Code flows.
examples:
- key_count: 2
  name: Trelica List Applications Example
  slug: trelica-list-applications-example
- key_count: 2
  name: Trelica List People Example
  slug: trelica-list-people-example
finops:
- has_sources: false
  method: generated
  name: Trelica Finops
  primary_unit: request
  service_category: API
  slug: trelica-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trelica.png
json_schemas:
- name: Trelica Application
  property_count: 10
  slug: trelica-application
- name: Trelica Contract
  property_count: 10
  slug: trelica-contract
- name: Trelica Person
  property_count: 10
  slug: trelica-person
json_structures:
- name: Trelica Application Structure
  property_count: 0
  slug: trelica-application-structure
jsonld:
- class_count: 23
  name: Trelica Context
  property_count: 15
  slug: trelica-context
layout: provider
modified: '2026-05-19'
name: Trelica
nav: Providers
network: true
overview: 'Trelica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Application Users API, Applications API, Assets API, and 5 more. Tagged areas include Contract Management, IT Management, License Management, SaaS Management, and Software Asset Management.


  The Trelica catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Trelica''s developer surface includes authentication, documentation, and 25 more developer resources.'
plans:
- name: Trelica Plans Pricing
  plan_count: 3
  slug: trelica-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Trelica Rate Limits
  slug: trelica-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trelica — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: trelica-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Trelica API Rules
  rule_count: 21
  severity_counts:
    error: 3
    hint: 0
    info: 5
    warn: 13
  slug: trelica-spectral-rules
scopes:
- name: Trelica Scopes
  scope_count: 9
  slug: trelica-scopes
  summary_line: 9 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: base
      contribution: -3.75
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.38
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 66.1
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trelica/trelica-2026-06-20T195649.png
security:
- kind: authentication
  name: Trelica Authentication
  slug: trelica-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Trelica Domain Security
  slug: trelica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trelica
tags:
- Contract Management
- IT Management
- License Management
- SaaS Management
- Software Asset Management
website: https://www.trelica.com
---
