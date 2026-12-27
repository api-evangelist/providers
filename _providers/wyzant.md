---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wyzant Agentic Access
  operation_count: 2
  slug: wyzant-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://data.wyzant.com
  baseurl_source: declared
  description: Bulk snapshot download of all active tutors.
  name: Wyzant Data Feed API
  slug: wyzant-data-feed-api
- baseURL: https://data.wyzant.com
  baseurl_source: declared
  description: Real-time search against the live tutor database.
  name: Wyzant Search API
  slug: wyzant-search-api
artifact_total: 11
collections:
- collection_type: open
  name: Wyzant Partner Data Data Feed API
  slug: open-wyzant-data-feed-api
- collection_type: open
  name: Wyzant Partner Data Data Feed Search API
  slug: open-wyzant-search-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.wyzant.com/feed/
- group: agent
  href: https://artifacts.apis.io/wyzant/agentic-access/wyzant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wyzant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wyzant/security/wyzant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wyzant-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wyzant/security/wyzant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wyzant-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wyzant
- group: company
  title: ''
  type: Website
  url: https://www.wyzant.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.wyzant.com/hc/en-us/articles/115005857526-API-Data-Feed-Documentation
- group: company
  title: ''
  type: PartnerProgram
  url: https://highered.wyzant.com/partner
- group: commercial
  href: https://artifacts.apis.io/wyzant/plans/wyzant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wyzant-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wyzant/rate-limits/wyzant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wyzant-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wyzant/finops/wyzant-finops.yml
  title: ''
  type: FinOps
  url: finops/wyzant-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.wyzant.com/feed
created: '2026-07-03'
description: Wyzant is a US tutoring marketplace that connects students with independent tutors for in-person and online lessons across thousands of subjects. It is a consumer product, not a developer platform - students book and pay for lessons through wyzant.com and pay a service fee on top of each tutor's hourly rate, and there is no public REST API for managing lessons, bookings, messages, or payments. Wyzant does, however, expose a real partner/affiliate data API and data feed at data.wyzant.com for approved affiliates (via the ShareASale-based partner program). These let a partner run real-time keyword/location searches against the live tutor database and download a full snapshot of all active tutors in XML or JSON, keyed by a per-partner API key, so partners can surface Wyzant tutors on their own sites and earn a per-lead bounty. Access requires a partner account; the API is not open to the general public.
finops:
- has_sources: true
  method: generated
  name: Wyzant Finops
  primary_unit: ''
  service_category: Education and Tutoring Marketplace
  slug: wyzant-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wyzant.png
layout: provider
modified: '2026-10-06'
name: Wyzant
nav: Providers
network: true
overview: 'Wyzant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Data Feed API and Search API. Tagged areas include Tutoring, Education, Marketplace, Tutors, and EdTech.


  The Wyzant catalog on APIs.io includes 1 Spectral governance ruleset.


  Wyzant''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Wyzant Plans Pricing
  plan_count: 2
  slug: wyzant-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: Wyzant Rate Limits
  slug: wyzant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Wyzant API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: wyzant-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 18.4
      score: 15.6
      weight: 0.15
    base: 27.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.07
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 27.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/wyzant/wyzant-2026-09-02T171037.png
security:
- kind: domain-security
  name: Wyzant Domain Security
  slug: wyzant-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wyzant Vulnerability Disclosure
  slug: wyzant-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wyzant
tags:
- Tutoring
- Education
- Marketplace
- Tutors
- EdTech
- Affiliates
- Partner API
- Data Feed
website: https://www.wyzant.com
---
