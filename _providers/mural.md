---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Mural Public API supports OAuth 2.0 with scopes, image and file uploads to murals, and CRUD on workspaces, rooms, murals, widgets, and members. Includes published rate limits, pagination, and erro
  name: Mural Public API
  slug: mural-public-api
- description: The Mural Enterprise API provides additional admin and management functionality for Enterprise plan customers (workspace administration, audit, identity).
  name: Mural Enterprise API
  slug: mural-enterprise-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/mural/security/mural-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mural-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mural/security/mural-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mural-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mural.co/
- group: start
  title: ''
  type: Portal
  url: https://developers.mural.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mural.co/pricing
- group: operate
  title: ''
  type: Community
  url: https://community.mural.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/muralco
- group: commercial
  href: https://artifacts.apis.io/mural/plans/mural-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mural-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mural/rate-limits/mural-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mural-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mural/finops/mural-finops.yml
  title: ''
  type: FinOps
  url: finops/mural-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.mural.co/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.mural.co/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.mural.co/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/mural/compliance/mural-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mural-compliance.yml
created: '2026-05-08'
description: Mural is a visual collaboration platform. It exposes both a Mural API and a Mural Enterprise API with OAuth 2.0 authentication, scope-based permissions, rate limiting, pagination, and a published OpenAPI specification. Postman workspace and Zapier integration are also available.
finops:
- has_sources: true
  method: generated
  name: Mural Finops
  primary_unit: ''
  service_category: Collaboration
  slug: mural-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mural.png
layout: provider
modified: '2026-05-08'
name: Mural
nav: Providers
network: true
overview: 'Mural is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Public API, and 1 more. Tagged areas include Collaboration, Whiteboard, Workshops, Enterprise, and OAuth.


  Mural''s developer surface includes developer portal, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Mural Plans Pricing
  plan_count: 1
  slug: mural-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Mural Rate Limits
  slug: mural-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 22.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mural/mural-2026-06-20T185858.png
security:
- kind: domain-security
  name: Mural Domain Security
  slug: mural-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mural Trust Center
  slug: mural-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: mural
tags:
- Collaboration
- Whiteboard
- Workshops
- Enterprise
- OAuth
- Authentication
website: https://www.mural.co/
---
