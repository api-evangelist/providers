---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: YourMembership Agentic Access
  operation_count: 12
  slug: yourmembership-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: https://ws.yourmembership.com
  baseurl_source: declared
  description: OAuth authentication for the YM REST API.
  name: YourMembership Authentication API
  slug: yourmembership-authentication-api
- baseURL: https://ws.yourmembership.com
  baseurl_source: declared
  description: Member certifications, credentials, and continuing-education credits. Modeled.
  name: YourMembership Certifications API
  slug: yourmembership-certifications-api
- baseURL: https://ws.yourmembership.com
  baseurl_source: declared
  description: YM Store orders, transactions, dues, and donation exports. Modeled.
  name: YourMembership Commerce and Sales API
  slug: yourmembership-commerce-and-sales-api
- baseURL: https://ws.yourmembership.com
  baseurl_source: declared
  description: Groups, messaging, journals, and community content. Modeled.
  name: YourMembership Content and Community API
  slug: yourmembership-content-and-community-api
- baseURL: https://ws.yourmembership.com
  baseurl_source: declared
  description: Events, event details, and registrations (YM Events module). Modeled.
  name: YourMembership Events API
  slug: yourmembership-events-api
- baseURL: https://ws.yourmembership.com
  baseurl_source: declared
  description: Member and contact records, profiles, and custom fields (confirmed MemberProfile / People endpoints).
  name: YourMembership Members API
  slug: yourmembership-members-api
artifact_total: 21
collections:
- collection_type: open
  name: YourMembership Authentication API
  slug: open-yourmembership-authentication-api
- collection_type: open
  name: YourMembership Authentication Certifications API
  slug: open-yourmembership-certifications-api
- collection_type: open
  name: YourMembership Authentication Commerce and Sales API
  slug: open-yourmembership-commerce-and-sales-api
- collection_type: open
  name: YourMembership Authentication Content and Community API
  slug: open-yourmembership-content-and-community-api
- collection_type: open
  name: YourMembership Authentication Events API
  slug: open-yourmembership-events-api
- collection_type: open
  name: YourMembership Authentication Members API
  slug: open-yourmembership-members-api
- collection_type: open
  name: YourMembership API
  slug: open-yourmembership
common:
- group: other
  href: https://artifacts.apis.io/yourmembership/capabilities/yourmembership-capability-edges.yml
  title: YourMembership Business Capability Map
  type: CapabilityMap
  url: capabilities/yourmembership-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yourmembership/agentic-access/yourmembership-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yourmembership-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yourmembership/security/yourmembership-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yourmembership-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yourmembership/authentication/yourmembership-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yourmembership-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yourmembership/scopes/yourmembership-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/yourmembership-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yourmembership
- group: company
  title: ''
  type: Website
  url: https://www.yourmembership.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.yourmembership.com/api/
- group: commercial
  href: https://artifacts.apis.io/yourmembership/plans/yourmembership-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yourmembership-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yourmembership/rate-limits/yourmembership-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yourmembership-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yourmembership/finops/yourmembership-finops.yml
  title: ''
  type: FinOps
  url: finops/yourmembership-finops.yml
created: '2026-07-05'
description: YourMembership is an association management system (AMS) and membership management platform for professional associations, nonprofits, clubs, and member-based organizations, covering member records and profiles, dues and membership types, events and registration, online community, e-commerce/store, fundraising, an online career center (YMCareers job board), and learning. It is owned by Community Brands (now operating under Momentive Software / the Personify portfolio). YourMembership exposes a documented developer API - a modern REST API (base https://ws.yourmembership.com, OAuth-authenticated, with a Swagger UI and a metadata document) plus a legacy XML/RPC API (v2.00), and a separate REST YMCareers API for the job-board product (base https://api.careerwebsite.com/v1). API access is license/partner gated - customers must license the REST API before an integration partner can connect - so the full Swagger reference is not publicly enumerable, and the endpoint set below is grounded
  in YourMembership's public integration guides and SDKs and otherwise honestly modeled.
finops:
- has_sources: true
  method: generated
  name: YourMembership Finops
  primary_unit: ''
  service_category: Association and Membership Management Software
  slug: yourmembership-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yourmembership.png
layout: provider
modified: '2026-07-05'
name: YourMembership
nav: Providers
network: true
overview: 'YourMembership publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Certifications API, Commerce and Sales API, and 3 more. Tagged areas include Membership Management, Association Management, AMS, Non-Profit, and Event.


  The YourMembership catalog on APIs.io includes 1 Spectral governance ruleset.


  YourMembership''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: YourMembership Plans Pricing
  plan_count: 4
  slug: yourmembership-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: YourMembership Rate Limits
  slug: yourmembership-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: YourMembership API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: yourmembership-rules
scopes:
- name: YourMembership Scopes
  scope_count: 2
  slug: yourmembership-scopes
  summary_line: 2 scopes · clientCredentials/authorizationCode
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 24.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 33.2
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/yourmembership/yourmembership-2026-09-02T171341.png
security:
- kind: authentication
  name: YourMembership Authentication
  slug: yourmembership-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: YourMembership Domain Security
  slug: yourmembership-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yourmembership
tags:
- Membership Management
- Association Management
- AMS
- Non-Profit
- Event
- Careers
- Community Brands
- Momentive Software
website: https://www.yourmembership.com
---
