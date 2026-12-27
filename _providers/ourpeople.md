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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: OurPeople Agentic Access
  operation_count: 6
  slug: ourpeople-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://example-api.ourpeople.co
  baseurl_source: declared
  description: Token issuance and refresh.
  name: OurPeople Authentication API
  slug: ourpeople-authentication-api
- baseURL: https://example-api.ourpeople.co
  baseurl_source: declared
  description: Inspect broadcasts, deliveries, and recipient engagement.
  name: OurPeople Broadcasts API
  slug: ourpeople-broadcasts-api
artifact_total: 12
collections:
- collection_type: open
  name: OurPeople Authentication API
  slug: open-ourpeople-authentication-api
- collection_type: open
  name: OurPeople Authentication Broadcasts API
  slug: open-ourpeople-broadcasts-api
- collection_type: open
  name: OurPeople API
  slug: open-ourpeople
common:
- group: commercial
  href: https://artifacts.apis.io/ourpeople/plans/ourpeople-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ourpeople-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ourpeople/rate-limits/ourpeople-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ourpeople-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ourpeople/finops/ourpeople-finops.yml
  title: ''
  type: FinOps
  url: finops/ourpeople-finops.yml
- group: other
  href: https://artifacts.apis.io/ourpeople/capabilities/ourpeople-capability-edges.yml
  title: OurPeople Business Capability Map
  type: CapabilityMap
  url: capabilities/ourpeople-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ourpeople/agentic-access/ourpeople-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ourpeople-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ourpeople/security/ourpeople-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ourpeople-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ourpeople/authentication/ourpeople-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ourpeople-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OurPeople
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/our-people-ltd
- group: start
  title: ''
  type: Portal
  url: https://developer.ourpeople.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ourpeople.com/
- group: company
  title: ''
  type: Website
  url: https://ourpeople.com/
- group: operate
  title: ''
  type: Support
  url: https://ourpeople.com/support
created: '2025-02-08'
description: The OurPeople API uses common standards to allow easy read and write access to your data. OurPeople is a frontline communications platform that helps organizations communicate with deskless workers.
finops:
- has_sources: false
  method: generated
  name: OurPeople Finops
  primary_unit: request
  service_category: API
  slug: ourpeople-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ourpeople.png
layout: provider
modified: '2026-05-19'
name: OurPeople
nav: Providers
network: true
overview: 'OurPeople publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Authentication API and Broadcasts API. Tagged areas include Communications, Workforce, and Frontline.


  The OurPeople catalog on APIs.io includes 1 Spectral governance ruleset.


  OurPeople''s developer surface includes authentication, developer portal, documentation, support, and 9 more developer resources.'
plans:
- name: OurPeople Plans Pricing
  plan_count: 3
  slug: ourpeople-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: OurPeople Rate Limits
  slug: ourpeople-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: OurPeople API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: ourpeople-rules
score:
  band: emerging
  composite: 24.6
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
    base: 26.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.62
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 24.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
screenshot: https://apis.io/screenshots/ourpeople/ourpeople-2026-06-20T191224.png
security:
- kind: authentication
  name: OurPeople Authentication
  slug: ourpeople-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OurPeople Domain Security
  slug: ourpeople-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ourpeople
tags:
- Communications
- Workforce
- Frontline
website: https://ourpeople.com/
---
