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
    mcp_server: documented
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
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Qlik Cloud Agentic Access
  operation_count: 32
  slug: qlik-cloud-agentic-access
  summary_line: 32 operations · 18 acting
api_count: 13
apis:
- description: WebSocket-based JSON-RPC API for direct interaction with the Qlik Associative Engine.
  name: Qlik Engine JSON API
  slug: qlik-engine-json-api
- description: APIs for data integration, ETL processes, and data pipeline management.
  name: Qlik Data Integration
  slug: qlik-data-integration
- description: API for managing app reloads and data refresh operations.
  name: Qlik Reload
  slug: qlik-reload
- description: Manage users, groups, and access control in Qlik Cloud.
  name: Qlik Users and Groups
  slug: qlik-users-and-groups
- description: Manage shared and personal spaces for organizing Qlik content.
  name: Qlik Spaces
  slug: qlik-spaces
- description: Create, manage, and interact with Qlik Sense applications.
  name: Qlik Apps
  slug: qlik-apps
- description: Create and manage automated workflows in Qlik Cloud.
  name: Qlik Automations
  slug: qlik-automations
- baseURL: https://your-tenant.region.qlikcloud.com
  baseurl_source: spec
  description: The Api Keys API from Qlik Cloud — 1 operation(s) for api keys.
  name: Qlik Cloud Api Keys API
  slug: qlik-cloud-api-keys-api
- baseURL: https://your-tenant.region.qlikcloud.com
  baseurl_source: spec
  description: The Apps API from Qlik Cloud — 6 operation(s) for apps.
  name: Qlik Cloud Apps API
  slug: qlik-cloud-apps-api
- baseURL: https://your-tenant.region.qlikcloud.com
  baseurl_source: spec
  description: The Csrf Token API from Qlik Cloud — 1 operation(s) for csrf token.
  name: Qlik Cloud Csrf Token API
  slug: qlik-cloud-csrf-token-api
- baseURL: https://your-tenant.region.qlikcloud.com
  baseurl_source: spec
  description: The Spaces API from Qlik Cloud — 4 operation(s) for spaces.
  name: Qlik Cloud Spaces API
  slug: qlik-cloud-spaces-api
- baseURL: https://your-tenant.region.qlikcloud.com
  baseurl_source: spec
  description: The Users API from Qlik Cloud — 6 operation(s) for users.
  name: Qlik Cloud Users API
  slug: qlik-cloud-users-api
- baseURL: https://your-tenant.region.qlikcloud.com
  baseurl_source: spec
  description: The Webhooks API from Qlik Cloud — 1 operation(s) for webhooks.
  name: Qlik Cloud Webhooks API
  slug: qlik-cloud-webhooks-api
artifact_total: 28
collections:
- collection_type: open
  name: Qlik Cloud REST Api Keys API
  slug: open-qlik-cloud-api-keys-api
- collection_type: open
  name: Qlik Cloud REST Api Keys Apps API
  slug: open-qlik-cloud-apps-api
- collection_type: open
  name: Qlik Cloud REST Api Keys Csrf Token API
  slug: open-qlik-cloud-csrf-token-api
- collection_type: open
  name: Qlik Cloud REST Api Keys Spaces API
  slug: open-qlik-cloud-spaces-api
- collection_type: open
  name: Qlik Cloud REST Api Keys Users API
  slug: open-qlik-cloud-users-api
- collection_type: open
  name: Qlik Cloud REST Api Keys Webhooks API
  slug: open-qlik-cloud-webhooks-api
- collection_type: open
  name: Qlik Cloud REST API
  slug: open-qlik-cloud
common:
- group: commercial
  href: https://artifacts.apis.io/qlik-cloud/plans/qlik-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qlik-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qlik-cloud/rate-limits/qlik-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qlik-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qlik-cloud/finops/qlik-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/qlik-cloud-finops.yml
- group: other
  href: https://artifacts.apis.io/qlik-cloud/capabilities/qlik-cloud-capability-edges.yml
  title: Qlik Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/qlik-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/qlik-cloud/agentic-access/qlik-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qlik-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qlik-cloud/security/qlik-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qlik-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qlik-cloud/authentication/qlik-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qlik-cloud-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qlik
- group: start
  title: ''
  type: GettingStarted
  url: https://qlik.dev/get-started
- group: auth
  title: ''
  type: Authentication
  url: https://qlik.dev/authenticate
- group: start
  title: ''
  type: Portal
  url: https://qlik.dev
- group: operate
  title: ''
  type: Community
  url: https://community.qlik.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qlik-oss
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qlik.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qlik.com/us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qlik.com/us/legal/privacy
- group: company
  title: ''
  type: Website
  url: https://www.qlik.com
- group: build
  title: ''
  type: Integrations
  url: https://www.qlik.com/us/partners
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/qlik-oss/qlik-mcp-registry
- group: commercial
  href: https://artifacts.apis.io/qlik-cloud/terms/qlik-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qlik-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qlik-cloud/eligibility/qlik-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qlik-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qlik-cloud/ai-preferences/qlik-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qlik-cloud-ai-preferences.yml
created: '2024-01-01'
description: Collection of APIs for Qlik Cloud platform, providing data integration, analytics, and visualization capabilities.
finops:
- has_sources: false
  method: generated
  name: Qlik Cloud Finops
  primary_unit: request
  service_category: API
  slug: qlik-cloud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qlik-cloud.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Qlik Cloud
nav: Providers
network: true
overview: 'Qlik Cloud is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including Api Keys API, Apps API, Csrf Token API, and 10 more. Tagged areas include Analytics, Business Intelligence, Cloud, Data Integration, and Software-as-a-Service.


  The Qlik Cloud catalog on APIs.io includes 1 Spectral governance ruleset.


  Qlik Cloud''s developer surface includes authentication, getting-started guide, developer portal, and 19 more developer resources.'
plans:
- name: Qlik Cloud Plans Pricing
  plan_count: 3
  slug: qlik-cloud-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Qlik Cloud Rate Limits
  slug: qlik-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Qlik Cloud API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: qlik-cloud-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 41.9
    discoverability: 60.0
    operational_transparency: 19.0
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qlik-cloud/qlik-cloud-2026-06-20T192341.png
security:
- kind: authentication
  name: Qlik Cloud Authentication
  slug: qlik-cloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qlik Cloud Domain Security
  slug: qlik-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qlik-cloud
tags:
- Analytics
- Business Intelligence
- Cloud
- Data Integration
- Software-as-a-Service
- Visualization
- Data Visualization
website: https://www.qlik.com
---
