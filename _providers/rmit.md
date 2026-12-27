---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agentic_access: derived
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
  score: 2.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 2
  name: RMIT University Agentic Access
  operation_count: 157
  slug: rmit-agentic-access
  summary_line: 157 operations · 81 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The RMIT Research Repository is RMIT University's open access research portal, powered by Clarivate's Esploro research information management platform. It provides public web-based discovery of RMIT p
  name: RMIT Research Repository (Esploro)
  slug: research-repository
artifact_total: 17
collections:
- collection_type: open
  name: Figshare altmetric API
  slug: open-rmit-altmetric-api
- collection_type: open
  name: Figshare altmetric articles API
  slug: open-rmit-articles-api
- collection_type: open
  name: Figshare altmetric authors API
  slug: open-rmit-authors-api
- collection_type: open
  name: Figshare altmetric collections API
  slug: open-rmit-collections-api
- collection_type: open
  name: Figshare altmetric institutions API
  slug: open-rmit-institutions-api
- collection_type: open
  name: Figshare altmetric oauth API
  slug: open-rmit-oauth-api
- collection_type: open
  name: Figshare altmetric other API
  slug: open-rmit-other-api
- collection_type: open
  name: Figshare altmetric profiles API
  slug: open-rmit-profiles-api
- collection_type: open
  name: Figshare altmetric projects API
  slug: open-rmit-projects-api
- collection_type: open
  name: Figshare altmetric symplectic API
  slug: open-rmit-symplectic-api
common:
- group: agent
  href: https://artifacts.apis.io/rmit/agentic-access/rmit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rmit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rmit/security/rmit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rmit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rmit/security/rmit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rmit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rmit.edu.au/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/RMIT-University
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/rmit-university/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/RMIT
- group: commercial
  href: https://artifacts.apis.io/rmit/plans/rmit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rmit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rmit/rate-limits/rmit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rmit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rmit/finops/rmit-finops.yml
  title: ''
  type: FinOps
  url: finops/rmit-finops.yml
- group: other
  href: https://artifacts.apis.io/rmit/review.yml
  title: ''
  type: Review
  url: review.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rmit.edu.au/news/all-news
coverage:
  detail: 1 institution-operated surface(s) remain, none of which publishes a machine-readable contract.
  reason: no_published_contract
  state: none
created: '2026-06-03'
description: 'RMIT University is a public research university in Melbourne, Australia, specializing in technology, design and enterprise, and ranked #123 in the QS World University Rankings 2025. RMIT does not operate a centralized, publicly documented developer portal. Its most accessible programmatic surface is its research output: the RMIT Research Repository runs on Clarivate''s Esploro platform, and RMIT''s research data is published via a Figshare-hosted repository whose records are exposed through the public Figshare REST API (api.figshare.com) and syndicated to Research Data Australia. Student-facing systems such as timetables, the curriculum catalogue, and identity/SSO sit behind authentication and are not offered as public APIs.'
finops:
- has_sources: true
  method: generated
  name: RMIT University Finops
  primary_unit: ''
  service_category: Education
  slug: rmit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rmit.png
layout: provider
modified: '2026-06-03'
name: RMIT University
nav: Providers
network: true
overview: 'RMIT University is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Research Data, and Open Access.


  RMIT University''s developer surface includes GitHub presence, engineering blog, and 10 more developer resources.'
plans:
- name: RMIT University Plans Pricing
  plan_count: 2
  slug: rmit-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: RMIT University Rate Limits
  slug: rmit-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 18.4
      score: 12.2
      weight: 0.15
    base: 13.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 8.7
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 12.6
  provenance:
    agentic_access: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rmit/rmit-2026-06-20T193137.png
security:
- kind: domain-security
  name: RMIT University Domain Security
  slug: rmit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RMIT University Vulnerability Disclosure
  slug: rmit-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: rmit
tags:
- Education
- Higher Education
- University
- Research Data
- Open Access
- Australia
website: https://www.rmit.edu.au/
---
