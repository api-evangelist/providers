---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/merlin-labs/security/merlin-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merlin-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merlinlabs.com/
- group: other
  title: ''
  type: Product
  url: https://merlinlabs.com/pilot/
- group: company
  title: ''
  type: About
  url: https://merlinlabs.com/company/
- group: company
  title: ''
  type: Blog
  url: https://merlinlabs.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://investors.merlinlabs.com/rss/news-releases.xml
- group: operate
  title: ''
  type: Support
  url: https://merlinlabs.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://merlinlabs.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://merlinlabs.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/merlinlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/merlinlabs/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/MerlinAero
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@merlin_labs
- group: company
  title: ''
  type: Careers
  url: https://merlinlabs.com/careers/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.merlinlabs.com/
- group: other
  title: ''
  type: SECFilings
  url: https://investors.merlinlabs.com/financial-information/sec-filings
- group: operate
  title: ''
  type: PressReleases
  url: https://investors.merlinlabs.com/news-events/news-releases
- group: agent
  href: https://artifacts.apis.io/merlin-labs/llms/merlin-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merlin-labs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/merlin-labs/plans/merlin-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/merlin-labs-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/merlin-labs/terms/merlin-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/merlin-labs-terms-of-service.yml
coverage:
  checked: '2026-08-25'
  detail: Merlin sells the Merlin Pilot as embedded flight-autonomy software inside aircraft programs (USSOCOM C-130J, USAF KC-135, Northrop Grumman, Honeywell, GE Aerospace, IAI) — merlinlabs.com is a six-page marketing site whose own sitemap lists only newsroom, company, careers and legal pages, and api./docs./developer.merlinlabs.com do not resolve in DNS at all.
  evidence:
  - status: 200
    url: https://merlinlabs.com/sitemap-0.xml
  - status: 404
    url: https://merlinlabs.com/openapi.json
  - status: 404
    url: https://merlinlabs.com/llms.txt
  - status: 404
    url: https://merlinlabs.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/merlinlabs
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: 'Merlin (Merlin Labs, Inc., NASDAQ: MRLN) is a Boston-headquartered aerospace and defense company founded in 2018 that builds takeoff-to-touchdown flight autonomy for legacy and next-generation aircraft. Its product is the Merlin Pilot, an aircraft-agnostic, AI-powered autonomy stack that pairs machine-learning mission planning with deterministic, hardcoded fallback flight systems, and that has flown hundreds of autonomous flights from test facilities in Kerikeri (New Zealand), Quonset Point (Rhode Island) and Bedford/Hanscom (Massachusetts). Merlin is a prime contractor to USSOCOM for C-130J autonomy, works with the U.S. Air Force on KC-135 tanker autonomy, and collaborates with Northrop Grumman, Honeywell, GE Aerospace and Israel Aerospace Industries. The company holds a New Zealand Part 146 aircraft design organization designation and reached Stage of Involvement 3 (SOI 3) with the Civil Aviation Authority of New Zealand in August 2026. Merlin became publicly traded in March
  2026 through a business combination with Inflection Point Acquisition Corp IV. Merlin sells embedded flight-autonomy software to aircraft OEMs, primes and government programs; it publishes no public developer program, API, SDK or machine-readable contract.'
image: https://merlinlabs.com/share.jpg
layout: provider
modified: '2026-08-25'
name: Merlin Labs
nav: Providers
network: true
overview: 'Merlin Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Aviation, Defense, and Autonomy.


  Merlin Labs'' developer surface includes engineering blog, support, YouTube channel, and 17 more developer resources.'
plans:
- name: Merlin Labs Plans Pricing
  plan_count: 0
  slug: merlin-labs-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/merlin-labs/merlin-labs-2026-09-02T150524.png
security:
- kind: domain-security
  name: Merlin Labs Domain Security
  slug: merlin-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: merlin-labs
tags:
- Company
- Aerospace
- Aviation
- Defense
- Autonomy
- Artificial Intelligence
- Flight Software
- Robotics
- Public Company
website: https://merlinlabs.com/
---
