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
    error_semantics: verified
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Warrant Agentic Access
  operation_count: 29
  slug: warrant-dev-agentic-access
  summary_line: 29 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.warrant.dev/v1
  baseurl_source: declared
  description: Real-time access checks and relationship queries.
  name: Warrant Check API
  slug: warrant-dev-check-api
- baseURL: https://api.warrant.dev/v1
  baseurl_source: declared
  description: The authorization model - object types and their relations.
  name: Warrant Object Types API
  slug: warrant-dev-object-types-api
- baseURL: https://api.warrant.dev/v1
  baseurl_source: declared
  description: Resources and subjects that participate in the authorization model.
  name: Warrant Objects API
  slug: warrant-dev-objects-api
- baseURL: https://api.warrant.dev/v1
  baseurl_source: declared
  description: Relationship tuples (access rules) between subjects and objects.
  name: Warrant Warrants API
  slug: warrant-dev-warrants-api
- baseURL: https://api.warrant.dev/v1
  baseurl_source: declared
  description: RBAC and entitlements convenience surface (roles, permissions, users, tenants, features, pricing tiers).
  name: Warrant Roles & Permissions API
  slug: warrant-dev-roles-permissions-api
artifact_total: 18
collections:
- collection_type: open
  name: Warrant Check API
  slug: open-warrant-dev-check-api
- collection_type: open
  name: Warrant Check Object Types API
  slug: open-warrant-dev-object-types-api
- collection_type: open
  name: Warrant Check Objects API
  slug: open-warrant-dev-objects-api
- collection_type: open
  name: Warrant Check Roles and Permissions API
  slug: open-warrant-dev-roles-and-permissions-api
- collection_type: open
  name: Warrant Check Warrants API
  slug: open-warrant-dev-warrants-api
- collection_type: open
  name: Warrant API (Retired)
  slug: open-warrant-dev
common:
- group: other
  href: https://artifacts.apis.io/warrant-dev/capabilities/warrant-dev-capability-edges.yml
  title: Warrant Business Capability Map
  type: CapabilityMap
  url: capabilities/warrant-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/warrant-dev/agentic-access/warrant-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warrant-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/warrant-dev/authentication/warrant-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warrant-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/warrant-dev/security/warrant-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warrant-dev-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/warrant-dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/warrant-dev
- group: company
  title: ''
  type: Website
  url: https://warrant.dev
- group: docs
  title: ''
  type: Documentation
  url: https://workos.com/docs/fga
- group: commercial
  href: https://artifacts.apis.io/warrant-dev/plans/warrant-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warrant-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/warrant-dev/rate-limits/warrant-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/warrant-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/warrant-dev/finops/warrant-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/warrant-dev-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.warrant.dev
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-07-11'
description: Warrant was a centralized, fine-grained authorization (FGA) and access control service inspired by Google Zanzibar, exposing a real-time REST API to define an authorization model, store relationships (warrants) between objects, and run low-latency access checks and queries. It supported relationship-based (ReBAC), role-based (RBAC), and attribute-based (ABAC) access control, plus entitlements such as pricing tiers and feature gating. The core engine is open source (Apache-2.0, github.com/warrant-dev/warrant) and self-hostable. Warrant was acquired by WorkOS on 2024-04-23 and folded into WorkOS FGA; the standalone hosted Warrant service (api.warrant.dev) and the Warrant-based WorkOS FGA were deprecated and sunset on 2025-11-15. This entry documents Warrant's public API surface historically - the endpoints modeled here reflect the documented api.warrant.dev v1/v2 API and are RETIRED. Current fine-grained authorization is offered through WorkOS; the open-source engine remains self-hostable.
finops:
- has_sources: true
  method: generated
  name: Warrant Finops
  primary_unit: ''
  service_category: Identity and Access Management
  slug: warrant-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/warrant-dev.png
layout: provider
modified: '2026-08-08'
name: Warrant
nav: Providers
network: true
overview: 'Warrant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Check API, Object Types API, Objects API, and 2 more. Tagged areas include Access Control, Authorization, Fine-Grained Authorization, FGA, and RBAC.


  The Warrant catalog on APIs.io includes 1 Spectral governance ruleset.


  Warrant''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Warrant Plans Pricing
  plan_count: 4
  slug: warrant-dev-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Warrant Rate Limits
  slug: warrant-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Warrant API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 2
  slug: warrant-dev-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.12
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
    contract_quality: 48.4
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/warrant-dev/warrant-dev-2026-06-20T201232.png
security:
- kind: authentication
  name: Warrant Authentication
  slug: warrant-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Warrant Domain Security
  slug: warrant-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: warrant-dev
tags:
- Access Control
- Authorization
- Fine-Grained Authorization
- FGA
- RBAC
- ReBAC
- ABAC
- Zanzibar
- Permissions
- Open Source
- Retired
website: https://warrant.dev
---
