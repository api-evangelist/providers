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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Blue Yonder Agentic Access
  operation_count: 7
  slug: blue-yonder-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- description: The Blue Yonder Demand Planning API enables access to demand forecasting models, statistical baselines, and demand signals for retail and manufacturing supply chains. REST APIs support integration wit
  name: Blue Yonder Demand Planning API
  slug: blue-yonder-demand-planning-api
- description: 'The Blue Yonder Transportation Management API enables access to transportation planning, carrier management, load optimization, and freight audit capabilities. REST APIs support carrier connectivity, '
  name: Blue Yonder Transportation Management API
  slug: blue-yonder-transportation-management-api
- description: Blue Yonder Connect - API & Expansion Pack provides an advanced integration suite with pre-built MuleSoft connectors, enhanced API management tools, and higher throughput capacity. Supports REST, SOAP
  name: Blue Yonder Connect API & Expansion Pack
  slug: blue-yonder-connect-api
- baseURL: https://api.blueyonder.example.com
  baseurl_source: declared
  description: Inventory positions and stock management
  name: blue-yonder Inventory API
  slug: blue-yonder-inventory-api
- baseURL: https://api.blueyonder.example.com
  baseurl_source: declared
  description: Outbound order management and picking
  name: blue-yonder Orders API
  slug: blue-yonder-orders-api
- baseURL: https://api.blueyonder.example.com
  baseurl_source: declared
  description: Inbound receiving and putaway
  name: blue-yonder Receipts API
  slug: blue-yonder-receipts-api
- baseURL: https://api.blueyonder.example.com
  baseurl_source: declared
  description: Warehouse task management
  name: blue-yonder Tasks API
  slug: blue-yonder-tasks-api
artifact_total: 22
collections:
- collection_type: open
  name: Blue Yonder Warehouse Management Inventory API
  slug: open-blue-yonder-inventory-api
- collection_type: open
  name: Blue Yonder Warehouse Management Inventory Orders API
  slug: open-blue-yonder-orders-api
- collection_type: open
  name: Blue Yonder Warehouse Management Inventory Receipts API
  slug: open-blue-yonder-receipts-api
- collection_type: open
  name: Blue Yonder Warehouse Management Inventory Tasks API
  slug: open-blue-yonder-tasks-api
- collection_type: open
  name: Blue Yonder Warehouse Management API
  slug: open-blue-yonder-warehouse-management
common:
- group: commercial
  href: https://artifacts.apis.io/blue-yonder/plans/blue-yonder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blue-yonder-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blue-yonder/rate-limits/blue-yonder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blue-yonder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blue-yonder/finops/blue-yonder-finops.yml
  title: ''
  type: FinOps
  url: finops/blue-yonder-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blueyonder.com/blog
- group: other
  href: https://artifacts.apis.io/blue-yonder/capabilities/blue-yonder-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/blue-yonder-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blue-yonder/agentic-access/blue-yonder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blue-yonder-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blue-yonder/security/blue-yonder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-yonder-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blue-yonder/authentication/blue-yonder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blue-yonder-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blue-yonder/scopes/blue-yonder-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blue-yonder-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blue-yonder
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blueyonder
- group: company
  title: ''
  type: Website
  url: https://blueyonder.com
- group: start
  title: ''
  type: Portal
  url: https://blueyonder.com/solutions/blue-yonder-platform
- group: docs
  title: ''
  type: Documentation
  url: https://blueyonder.com/solutions/blue-yonder-platform
- group: start
  title: ''
  type: GettingStarted
  url: https://info.blueyonder.com/blue-yonder-platform/what-is-blue-yonder-connect-api-expansion-pack
- group: company
  title: ''
  type: Blog
  url: https://blog.blueyonder.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/blue-yonder/refs/heads/main/openapi/blue-yonder-warehouse-management-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/blue-yonder/refs/heads/main/json-schema/blue-yonder-inventory-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/blue-yonder/refs/heads/main/json-ld/blue-yonder-context.jsonld
description: Transforming supply chains through an end-to-end platform for planning, execution, commerce and returns.
finops:
- has_sources: true
  method: generated
  name: Blue Yonder Finops
  primary_unit: ''
  service_category: Supply Chain SaaS
  slug: blue-yonder-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blue-yonder.png
json_schemas:
- name: Blue Yonder Inventory Position
  property_count: 15
  slug: blue-yonder-inventory
jsonld:
- class_count: 0
  name: Blue Yonder Context
  property_count: 4
  slug: blue-yonder-context
layout: provider
modified: '2026-10-06'
name: Blue Yonder
nav: Providers
network: true
overview: 'Blue Yonder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including blue-yonder Inventory API, blue-yonder Orders API, blue-yonder Receipts API, and 4 more. Tagged areas include Supply Chain, Forecasting, Retail, Logistics, and API Management.


  The Blue Yonder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blue Yonder''s developer surface includes engineering blog, authentication, developer portal, documentation, getting-started guide, and 14 more developer resources.'
plans:
- name: Blue Yonder Plans Pricing
  plan_count: 1
  slug: blue-yonder-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Blue Yonder Rate Limits
  slug: blue-yonder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Blue Yonder — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: blue-yonder-jsonschema-spectral-rules
scopes:
- name: Blue Yonder Scopes
  scope_count: 2
  slug: blue-yonder-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 57.9
    developer_ergonomics: 45.2
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blue-yonder/blue-yonder-2026-06-20T173532.png
security:
- kind: authentication
  name: Blue Yonder Authentication
  slug: blue-yonder-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Blue Yonder Domain Security
  slug: blue-yonder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blue-yonder
tags:
- Supply Chain
- Forecasting
- Retail
- Logistics
- API Management
website: https://blueyonder.com
---
