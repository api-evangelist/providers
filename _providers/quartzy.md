---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Quartzy Agentic Access
  operation_count: 17
  slug: quartzy-agentic-access
  summary_line: 17 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.quartzy.com
  baseurl_source: declared
  conformant_ops: 0
  description: Lab inventory items and their physical instances.
  name: Quartzy Inventory Items API
  slug: quartzy-inventory-items-api
- baseURL: https://api.quartzy.com
  baseurl_source: declared
  conformant_ops: 0
  description: Labs within an organization; the scope for inventory and ordering.
  name: Quartzy Labs API
  slug: quartzy-labs-api
- baseURL: https://api.quartzy.com
  baseurl_source: declared
  conformant_ops: 0
  description: Procurement requests moving through Quartzy's ordering workflow.
  name: Quartzy Order Requests API
  slug: quartzy-order-requests-api
- baseURL: https://api.quartzy.com
  baseurl_source: declared
  conformant_ops: 0
  description: Item type categories used to classify inventory and requests.
  name: Quartzy Types API
  slug: quartzy-types-api
- baseURL: https://api.quartzy.com
  baseurl_source: declared
  conformant_ops: 1
  description: The authenticated user and service health.
  name: Quartzy User API
  slug: quartzy-user-api
- baseURL: https://api.quartzy.com
  baseurl_source: declared
  conformant_ops: 0
  description: Event subscriptions for inventory and order-request changes.
  name: Quartzy Webhooks API
  slug: quartzy-webhooks-api
artifact_total: 22
collections:
- collection_type: open
  name: Quartzy Public Inventory Items API
  slug: open-quartzy-inventory-items-api
- collection_type: open
  name: Quartzy Public Inventory Items Labs API
  slug: open-quartzy-labs-api
- collection_type: open
  name: Quartzy Public Inventory Items Order Requests API
  slug: open-quartzy-order-requests-api
- collection_type: open
  name: Quartzy Public Inventory Items Types API
  slug: open-quartzy-types-api
- collection_type: open
  name: Quartzy Public Inventory Items User API
  slug: open-quartzy-user-api
- collection_type: open
  name: Quartzy Public Inventory Items Webhooks API
  slug: open-quartzy-webhooks-api
- collection_type: open
  name: Quartzy Public API
  slug: open-quartzy
common:
- group: other
  href: https://artifacts.apis.io/quartzy/capabilities/quartzy-capability-edges.yml
  title: Quartzy Business Capability Map
  type: CapabilityMap
  url: capabilities/quartzy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quartzy/agentic-access/quartzy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quartzy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quartzy/security/quartzy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quartzy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quartzy/security/quartzy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quartzy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quartzy/authentication/quartzy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quartzy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quartzy/scopes/quartzy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/quartzy-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quartzy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quartzy
- group: company
  title: ''
  type: Website
  url: https://www.quartzy.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quartzy.com/api/
- group: commercial
  href: https://artifacts.apis.io/quartzy/plans/quartzy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quartzy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quartzy/rate-limits/quartzy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quartzy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quartzy/finops/quartzy-finops.yml
  title: ''
  type: FinOps
  url: finops/quartzy-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://support.quartzy.com/hc/en-us/articles/5333106670747-Quartzy-API-and-Webhooks
created: '2026-07-04'
description: Quartzy is a lab management platform for life science teams that combines inventory management, supply ordering, and procurement in one place. Labs track every consumable, reagent, and piece of equipment, submit and approve order requests, and buy from a catalog of millions of lab products. Quartzy exposes a documented public REST API at api.quartzy.com so teams can create and update inventory items and order requests from external systems - ELNs, LIMS, and homegrown tools - and subscribe to webhooks for inventory and order-request events. The API is authenticated with a per-user AccessToken (Access-Token header) or OAuth2, and is available to all Quartzy accounts.
finops:
- has_sources: true
  method: generated
  name: Quartzy Finops
  primary_unit: ''
  service_category: Lab Management and Procurement Software
  slug: quartzy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quartzy.png
layout: provider
modified: '2026-07-04'
name: Quartzy
nav: Providers
network: true
overview: 'Quartzy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Inventory Items API, Labs API, Order Requests API, and 3 more. Tagged areas include Lab Management, Inventory, Life Sciences, Procurement, and Ordering.


  The Quartzy catalog on APIs.io includes 1 Spectral governance ruleset.


  Quartzy''s developer surface includes authentication, documentation, support, and 11 more developer resources.'
plans:
- name: Quartzy Plans Pricing
  plan_count: 3
  slug: quartzy-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Quartzy Rate Limits
  slug: quartzy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Quartzy API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: quartzy-rules
scopes:
- name: Quartzy Scopes
  scope_count: 0
  slug: quartzy-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 12.1
      score: 22.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.6
    developer_ergonomics: 33.7
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quartzy/quartzy-2026-09-02T152632.png
security:
- kind: authentication
  name: Quartzy Authentication
  slug: quartzy-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Quartzy Domain Security
  slug: quartzy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quartzy Vulnerability Disclosure
  slug: quartzy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: quartzy
tags:
- Lab Management
- Inventory
- Life Sciences
- Procurement
- Ordering
- Laboratory
- Webhook
website: https://www.quartzy.com
---
