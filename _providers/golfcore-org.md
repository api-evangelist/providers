---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only public data for golf courses in the GolfCore library.
  name: GolfCore Course Data API
  slug: golfcore-course-data-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/golfcore-org/plans/golfcore-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/golfcore-org-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/golfcore-org/authentication/golfcore-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/golfcore-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/golfcore-org/conformance/golfcore-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/golfcore-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/golfcore-org/llms/golfcore-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golfcore-org-llms.txt
- group: other
  href: https://artifacts.apis.io/golfcore-org/a2a/golfcore-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/golfcore-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/golfcore-org/well-known/golfcore-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/golfcore-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/golfcore-org/hosts/golfcore-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/golfcore-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/golfcore-org/vendors/golfcore-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/golfcore-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.golfcore.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.golfcore.org/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.golfcore.org/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://www.golfcore.org/developers/docs/
- group: auth
  href: https://artifacts.apis.io/golfcore-org/security/golfcore-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golfcore-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.golfcore.org/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://golfcore.org/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.golfcore.org/.well-known/agent-skills/index.json
created: '2026-11-10'
description: GolfCore is a golf GPS app with green maps, wind modeled over each hole, a free scorecard and Shot Tracer, plus club software for tee sheets, tournaments and caddie programs. It offers yardages to every green, contour maps showing breaks, and wind data for players, available on iOS, Android, Apple Watch and Wear OS.
image: https://www.golfcore.org/images/og.jpg?v=5
layout: provider
modified: '2026-11-10'
name: GolfCore
nav: Providers
network: true
overview: 'GolfCore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Golf, GPS, Sports, and Mobile App.


  GolfCore''s developer surface includes authentication, API reference, and 14 more developer resources.'
plans:
- name: GolfCore Plans Pricing
  plan_count: 7
  slug: golfcore-org-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 23.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.44
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/golfcore-org/golfcore-org-2026-12-08T212818.png
security:
- kind: authentication
  name: GolfCore Authentication
  slug: golfcore-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GolfCore Domain Security
  slug: golfcore-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: golfcore-org
tags:
- Golf
- GPS
- Sports
- Mobile App
website: https://www.golfcore.org/
---
