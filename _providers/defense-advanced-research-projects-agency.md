---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: The DARPA RSS feed publishes the latest news, program announcements, and opportunities posted by the agency. Unlike a developer API, the feed is consumed via standard RSS readers and HTTP clients.
  name: DARPA News RSS Feed
  slug: darpa-news-rss
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/defense-advanced-research-projects-agency/plans/defense-advanced-research-projects-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defense-advanced-research-projects-agency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defense-advanced-research-projects-agency/rate-limits/defense-advanced-research-projects-agency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defense-advanced-research-projects-agency-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defense-advanced-research-projects-agency/finops/defense-advanced-research-projects-agency-finops.yml
  title: ''
  type: FinOps
  url: finops/defense-advanced-research-projects-agency-finops.yml
- group: auth
  href: https://artifacts.apis.io/defense-advanced-research-projects-agency/security/defense-advanced-research-projects-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defense-advanced-research-projects-agency-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/darpa
- group: company
  title: ''
  type: Website
  url: https://www.darpa.mil
- group: company
  title: ''
  type: About
  url: https://www.darpa.mil/about
- group: company
  title: ''
  type: News
  url: https://www.darpa.mil/news
- group: other
  title: ''
  type: Opportunities
  url: https://www.darpa.mil/work-with-us/opportunities
- group: company
  title: ''
  type: Blog
  url: https://www.darpa.mil/rss.xml
created: '2024-12-03'
description: 'Since 1958, DARPA has held to an enduring mission: to create technological surprise for U.S. national security. Working with innovators inside and outside government, DARPA invests in transformational breakthroughs across biological technologies, defense sciences, information innovation, microsystems, strategic technology, and tactical technology. DARPA does not expose public developer APIs but does publish an RSS news feed and program information through its website.'
finops:
- has_sources: false
  method: generated
  name: Defense Advanced Research Projects Agency Finops
  primary_unit: request
  service_category: API
  slug: defense-advanced-research-projects-agency-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defense-advanced-research-projects-agency.png
layout: provider
modified: '2026-04-28'
name: Defense Advanced Research Projects Agency
nav: Providers
network: true
overview: 'Defense Advanced Research Projects Agency is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Defense, Research, Department of Defense, and DARPA.


  Defense Advanced Research Projects Agency''s developer surface includes product news, engineering blog, and 8 more developer resources.'
plans:
- name: Defense Advanced Research Projects Agency Plans Pricing
  plan_count: 3
  slug: defense-advanced-research-projects-agency-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Defense Advanced Research Projects Agency Rate Limits
  slug: defense-advanced-research-projects-agency-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 10.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defense-advanced-research-projects-agency/defense-advanced-research-projects-agency-2026-06-20T175818.png
security:
- kind: domain-security
  name: Defense Advanced Research Projects Agency Domain Security
  slug: defense-advanced-research-projects-agency-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: defense-advanced-research-projects-agency
tags:
- Federal Government
- Defense
- Research
- Department of Defense
- DARPA
- Innovation
website: https://www.darpa.mil
---
