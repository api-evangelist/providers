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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Jelly Belly Agentic Access
  operation_count: 10
  slug: jelly-belly-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: The Jelly Belly Wiki API is a community-built, read-only REST API that provides detailed information about Jelly Belly beans, including flavor details, facts, milestones, and recipes. It is designed a
  name: Jelly Belly Wiki API
  slug: jelly-belly-wiki-api
- baseURL: https://jellybellywikiapi.onrender.com
  baseurl_source: spec
  description: The Beans API from Jelly Belly — 2 operation(s) for beans.
  name: Jelly Belly Beans API
  slug: jelly-belly-beans-api
- baseURL: https://jellybellywikiapi.onrender.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Combinations API from Jelly Belly — 2 operation(s) for combinations.
  name: Jelly Belly Combinations API
  slug: jelly-belly-combinations-api
- baseURL: https://jellybellywikiapi.onrender.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Facts API from Jelly Belly — 2 operation(s) for facts.
  name: Jelly Belly Facts API
  slug: jelly-belly-facts-api
- baseURL: https://jellybellywikiapi.onrender.com
  baseurl_source: spec
  conformant_ops: 0
  description: The MileStones API from Jelly Belly — 2 operation(s) for milestones.
  name: Jelly Belly MileStones API
  slug: jelly-belly-milestones-api
- baseURL: https://jellybellywikiapi.onrender.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Recipes API from Jelly Belly — 2 operation(s) for recipes.
  name: Jelly Belly Recipes API
  slug: jelly-belly-recipes-api
artifact_total: 18
collections:
- collection_type: open
  name: Jelly Belly Wiki Beans API
  slug: open-jelly-belly-beans-api
- collection_type: open
  name: Jelly Belly Wiki Beans Combinations API
  slug: open-jelly-belly-combinations-api
- collection_type: open
  name: Jelly Belly Wiki Beans Facts API
  slug: open-jelly-belly-facts-api
- collection_type: open
  name: Jelly Belly Wiki Beans MileStones API
  slug: open-jelly-belly-milestones-api
- collection_type: open
  name: Jelly Belly Wiki Beans Recipes API
  slug: open-jelly-belly-recipes-api
- collection_type: open
  name: Jelly Belly Wiki API
  slug: open-jelly-belly
common:
- group: commercial
  href: https://artifacts.apis.io/jelly-belly/plans/jelly-belly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jelly-belly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jelly-belly/rate-limits/jelly-belly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jelly-belly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jelly-belly/finops/jelly-belly-finops.yml
  title: ''
  type: FinOps
  url: finops/jelly-belly-finops.yml
- group: agent
  href: https://artifacts.apis.io/jelly-belly/agentic-access/jelly-belly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jelly-belly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jelly-belly/security/jelly-belly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jelly-belly-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jelly-belly-candy-company
- group: company
  title: ''
  type: Website
  url: https://www.jellybelly.com/
- group: company
  title: ''
  type: About
  url: https://www.jellybelly.com/our-heritage
- group: other
  title: ''
  type: VisitorCenter
  url: https://www.jellybelly.com/visitor-center
- group: learn
  title: ''
  type: Recipes
  url: https://www.jellybelly.com/beanspiration
- group: other
  title: ''
  type: WhereToBuy
  url: https://www.jellybelly.com/where-to-buy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jellybelly.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jellybelly.com/terms-use
- group: other
  title: ''
  type: Accessibility
  url: https://www.jellybelly.com/accessibility
- group: other
  href: https://artifacts.apis.io/jelly-belly/privacy/jelly-belly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jelly-belly-privacy-policy.yml
created: '2024-11-14'
description: Jelly Belly is the iconic American gourmet jelly bean candy company, owned by Ferrara Candy Company, known for its signature flavor assortments, themed collections, and historical association with American culture. This repository indexes the company's web properties and the community Jelly Belly Wiki API which catalogs Jelly Belly beans, flavors, recipes, facts, and milestones.
finops:
- has_sources: false
  method: generated
  name: Jelly Belly Finops
  primary_unit: request
  service_category: API
  slug: jelly-belly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jelly-belly.png
layout: provider
modified: '2026-04-28'
name: Jelly Belly
nav: Providers
network: true
overview: 'Jelly Belly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Beans API, Combinations API, Facts API, and 3 more. Tagged areas include Beans, Candy, Confectionery, Food, and Jelly Beans.


  The Jelly Belly catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Jelly Belly Plans Pricing
  plan_count: 3
  slug: jelly-belly-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Jelly Belly Rate Limits
  slug: jelly-belly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Jelly Belly API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: jelly-belly-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 47.2
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 24.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/jelly-belly/jelly-belly-2026-06-20T183718.png
security:
- kind: domain-security
  name: Jelly Belly Domain Security
  slug: jelly-belly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jelly-belly
tags:
- Beans
- Candy
- Confectionery
- Food
- Jelly Beans
- Recipes
website: https://www.jellybelly.com/
---
