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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Tribute Technology Agentic Access
  operation_count: 8
  slug: tributetech-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.tributecenteronline.com
  baseurl_source: declared
  description: Exchange a funeral-home credential triple for a bearer token.
  name: Tribute Technology Authentication API
  slug: tributetech-authentication-api
- baseURL: https://api.tributecenteronline.com
  baseurl_source: declared
  description: Obituary cases pushed to the Tribute Store, and their retrieval.
  name: Tribute Technology Obituaries API
  slug: tributetech-obituaries-api
- baseURL: https://api.tributecenteronline.com
  baseurl_source: declared
  description: Funeral-home rooftops (serving locations) that obituaries attach to.
  name: Tribute Technology Serving Locations API
  slug: tributetech-serving-locations-api
artifact_total: 14
collections:
- collection_type: open
  name: Tribute Store Authentication API
  slug: open-tributetech-authentication-api
- collection_type: open
  name: Tribute Store Authentication Obituaries API
  slug: open-tributetech-obituaries-api
- collection_type: open
  name: Tribute Store Authentication Serving Locations API
  slug: open-tributetech-serving-locations-api
- collection_type: open
  name: Tribute Store API
  slug: open-tributetech
common:
- group: agent
  href: https://artifacts.apis.io/tributetech/agentic-access/tributetech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tributetech-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tributetech/security/tributetech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tributetech-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tributetech/authentication/tributetech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tributetech-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tributetechnology
- group: company
  title: ''
  type: Website
  url: https://www.tributetech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://awheeler.funeraltechweb2.com/additional-service-info/file/3/Tribute%20Store%20API%20Documentation%201.1.pdf
- group: commercial
  href: https://artifacts.apis.io/tributetech/plans/tributetech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tributetech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tributetech/rate-limits/tributetech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tributetech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tributetech/finops/tributetech-finops.yml
  title: ''
  type: FinOps
  url: finops/tributetech-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tributetech.com/blog
created: '2026-07-03'
description: Tribute Technology is a funeral-home technology company serving over 9,000 funeral homes across the US and Canada with obituary publishing, memorial websites, funeral-home management software, online payments (Tribute Pay), and e-commerce (flowers and personalized products) through the Tribute Store. For partners, Tribute Technology exposes the Tribute Store API - a partner-gated, REST-style JSON API that lets funeral-home case-management systems authenticate a funeral home, push its serving locations (rooftops), and push obituary cases that automatically provision a personalized Tribute Store page for each deceased. Access requires a Provider credential, an IP allowlist, and a per-funeral-home HostName/UserName/Password triple exchanged for a bearer token; there is no public self-service developer portal.
finops:
- has_sources: true
  method: generated
  name: Tribute Technology Finops
  primary_unit: ''
  service_category: Software and E-commerce
  slug: tributetech-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tributetech.png
layout: provider
modified: '2026-07-03'
name: Tribute Technology
nav: Providers
network: true
overview: 'Tribute Technology publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, Obituaries API, and Serving Locations API. Tagged areas include Funeral Technology, Obituaries, Memorials, Funeral Homes, and E-Commerce.


  The Tribute Technology catalog on APIs.io includes 1 Spectral governance ruleset.


  Tribute Technology''s developer surface includes authentication, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Tribute Technology Plans Pricing
  plan_count: 3
  slug: tributetech-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Tribute Technology Rate Limits
  slug: tributetech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Tribute Technology API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: tributetech-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 29.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.29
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
    contract_quality: 54.7
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/tributetech/tributetech-2026-09-02T164227.png
security:
- kind: authentication
  name: Tribute Technology Authentication
  slug: tributetech-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tribute Technology Domain Security
  slug: tributetech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tributetech
tags:
- Funeral Technology
- Obituaries
- Memorials
- Funeral Homes
- E-Commerce
- Death Care
- Case Management
website: https://www.tributetech.com/
---
