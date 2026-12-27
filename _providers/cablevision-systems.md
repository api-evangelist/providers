---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - security
  - '{''url'': ''https://www.alticeusa.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.optimum.com/about-us/ — a different registrable domain (alticeusa.com -> optimum.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/cablevision-systems/plans/cablevision-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cablevision-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cablevision-systems/rate-limits/cablevision-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cablevision-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cablevision-systems/finops/cablevision-systems-finops.yml
  title: ''
  type: FinOps
  url: finops/cablevision-systems-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.optimum.com/about-us/news
- group: auth
  href: https://artifacts.apis.io/cablevision-systems/security/cablevision-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cablevision-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alticeusa.com
- group: other
  title: ''
  type: Consumer Brand
  url: https://www.optimum.com
- group: company
  title: ''
  type: Investor Relations
  url: https://www.alticeusa.com/investors
- group: company
  title: ''
  type: Newsroom
  url: https://www.alticeusa.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.alticeusa.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alticeusa.com/privacy-policy
created: '2026-03-23'
description: Cablevision Systems was a U.S. cable television company that provided telecommunications and television services (Optimum TV, Optimum Online, Optimum Voice) in the New York metropolitan area. It was acquired by Altice in 2016 and now operates as part of Altice USA under the Optimum consumer brand.
finops:
- has_sources: true
  method: generated
  name: Cablevision Systems Finops
  primary_unit: ''
  service_category: Telecommunications / Cable ISP
  slug: cablevision-systems-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cablevision-systems.png
layout: provider
modified: '2026-10-06'
name: Cablevision Systems
nav: Providers
network: true
overview: 'Cablevision Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Cable, Internet, Television, and Altice USA.


  Cablevision Systems'' developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Cablevision Systems Plans Pricing
  plan_count: 0
  slug: cablevision-systems-plans-pricing
press:
- date: ''
  title: Cablevision Seeks Adelphia for $16 Billion 04/06/2005
  url: https://www.mediapost.com/publications/article/28973/cablevision-seeks-adelphia-for-16-billion.html
- date: ''
  title: Cablevision Systems Corporation
  url: https://www.nytimes.com/topic/company/cablevision-systems-corporation
- date: ''
  title: Cablevision Launches Satellite
  url: https://www.lightreading.com/cable-technology/cablevision-launches-satellite
- date: ''
  title: Cablevision Unveils New Optimum Logo, Launches ...
  url: https://www.prnewswire.com/news-releases/cablevision-unveils-new-optimum-logo-launches-consumer-focused-branding-campaign-168779316.html
- date: ''
  title: 2025 Columbia-Dream Sports AI Innovation Symposium
  url: https://www.newswise.com/articles/2025-columbia-dream-sports-ai-innovation-symposium
random_paper: 4
rate_limits:
- limit_count: 0
  name: Cablevision Systems Rate Limits
  slug: cablevision-systems-rate-limits
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cablevision Systems Domain Security
  slug: cablevision-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cablevision-systems
tags:
- Telecommunications
- Cable
- Internet
- Television
- Altice USA
- Optimum
- Company
- Fortune 500
website: https://www.alticeusa.com
---
