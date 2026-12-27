---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: MemberClicks Agentic Access
  operation_count: 17
  slug: memberclicks-agentic-access
  summary_line: 17 operations · 4 acting
api_count: 1
apis:
- baseURL: https://{orgId}.memberclicks.net/api/v1
  baseurl_source: declared
  description: Profile schema - built-in and custom fields.
  name: MemberClicks Attributes API
  slug: memberclicks-attributes-api
- baseURL: https://{orgId}.memberclicks.net/api/v1
  baseurl_source: declared
  description: OAuth 2.0 token issuance.
  name: MemberClicks Authorization API
  slug: memberclicks-authorization-api
- baseURL: https://{orgId}.memberclicks.net/api/v1
  baseurl_source: declared
  description: Continuing education credits.
  name: MemberClicks Continuing Education API
  slug: memberclicks-continuing-education-api
- baseURL: https://{orgId}.memberclicks.net/api/v1
  baseurl_source: declared
  description: Events and registration (modeled paths).
  name: MemberClicks Events API
  slug: memberclicks-events-api
- baseURL: https://{orgId}.memberclicks.net/api/v1
  baseurl_source: declared
  description: Group membership (modeled paths).
  name: MemberClicks Groups API
  slug: memberclicks-groups-api
- baseURL: https://{orgId}.memberclicks.net/api/v1
  baseurl_source: declared
  description: Search over the membership database.
  name: MemberClicks Profile Search API
  slug: memberclicks-profile-search-api
- baseURL: https://{orgId}.memberclicks.net/api/v1
  baseurl_source: declared
  description: Member / contact profile records.
  name: MemberClicks Profiles API
  slug: memberclicks-profiles-api
- baseURL: https://{orgId}.memberclicks.net/api/v1
  baseurl_source: declared
  description: Member types and statuses.
  name: MemberClicks Reference Data API
  slug: memberclicks-reference-data-api
artifact_total: 25
collections:
- collection_type: open
  name: MemberClicks MC Professional Attributes API
  slug: open-memberclicks-attributes-api
- collection_type: open
  name: MemberClicks MC Professional Attributes Authorization API
  slug: open-memberclicks-authorization-api
- collection_type: open
  name: MemberClicks MC Professional Attributes Continuing Education API
  slug: open-memberclicks-continuing-education-api
- collection_type: open
  name: MemberClicks MC Professional Attributes Events API
  slug: open-memberclicks-events-api
- collection_type: open
  name: MemberClicks MC Professional Attributes Groups API
  slug: open-memberclicks-groups-api
- collection_type: open
  name: MemberClicks MC Professional Attributes Profile Search API
  slug: open-memberclicks-profile-search-api
- collection_type: open
  name: MemberClicks MC Professional Attributes Profiles API
  slug: open-memberclicks-profiles-api
- collection_type: open
  name: MemberClicks MC Professional Attributes Reference Data API
  slug: open-memberclicks-reference-data-api
- collection_type: open
  name: MemberClicks MC Professional API
  slug: open-memberclicks
common:
- group: company
  title: ''
  type: Blog
  url: https://memberclicks.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://memberclicks.com/feed/
- group: other
  href: https://artifacts.apis.io/memberclicks/capabilities/memberclicks-capability-edges.yml
  title: MemberClicks Business Capability Map
  type: CapabilityMap
  url: capabilities/memberclicks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/memberclicks/agentic-access/memberclicks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/memberclicks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/memberclicks/security/memberclicks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memberclicks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/memberclicks/authentication/memberclicks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/memberclicks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/memberclicks/scopes/memberclicks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/memberclicks-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/memberclicks
- group: company
  title: ''
  type: Website
  url: https://memberclicks.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.memberclicks.com/hc/en-us/sections/14749781143437-API
- group: start
  title: ''
  type: SignUp
  url: https://help.memberclicks.com/hc/en-us/articles/18581108667021-API-Management
- group: commercial
  href: https://artifacts.apis.io/memberclicks/plans/memberclicks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memberclicks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/memberclicks/rate-limits/memberclicks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/memberclicks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/memberclicks/finops/memberclicks-finops.yml
  title: ''
  type: FinOps
  url: finops/memberclicks-finops.yml
created: '2026-07-05'
description: MemberClicks is association and membership management software owned by Personify (marketed as "MemberClicks by Personify"). Its flagship MC Professional platform (formerly branded "Oasis") is an all-in-one AMS for professional associations, chambers, and trade groups - covering member profiles and databases, dues and invoicing, event registration, email and communications, community groups, and websites. MemberClicks exposes a documented public/partner developer API - the MC Professional API, a JSON REST interface protected by the OAuth 2.0 authorization framework and hosted per organization at https://{orgId}.memberclicks.net. The API is intended for developers with technical expertise; MemberClicks support does not assist with custom integrations. Access to profile, event, and related data is gated behind per-organization OAuth client credentials rather than open self-serve signup.
finops:
- has_sources: true
  method: generated
  name: MemberClicks Finops
  primary_unit: ''
  service_category: Management and Governance
  slug: memberclicks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/memberclicks.png
layout: provider
modified: '2026-10-06'
name: MemberClicks
nav: Providers
network: true
overview: 'MemberClicks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Attributes API, Authorization API, Continuing Education API, and 5 more. Tagged areas include Membership Management, Association Management, AMS, Non-Profit, and Event.


  The MemberClicks catalog on APIs.io includes 1 Spectral governance ruleset.


  MemberClicks'' developer surface includes engineering blog, authentication, documentation, signup flow, and 10 more developer resources.'
plans:
- name: MemberClicks Plans Pricing
  plan_count: 3
  slug: memberclicks-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: MemberClicks Rate Limits
  slug: memberclicks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: MemberClicks API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: memberclicks-rules
scopes:
- name: MemberClicks Scopes
  scope_count: 2
  slug: memberclicks-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.48
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 32.5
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
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/memberclicks/memberclicks-2026-08-07T172453.png
security:
- kind: authentication
  name: MemberClicks Authentication
  slug: memberclicks-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: MemberClicks Domain Security
  slug: memberclicks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: memberclicks
tags:
- Membership Management
- Association Management
- AMS
- Non-Profit
- Event
- CRM
- Personify
website: https://memberclicks.com
---
