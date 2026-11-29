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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ford Motor Company Agentic Access
  operation_count: 1
  slug: ford-motor-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.ford.com
  baseurl_source: declared
  description: Automotive operations
  name: ford-motor Automotive API
  slug: ford-motor-automotive-api
artifact_total: 10
collections:
- collection_type: open
  name: Ford Developer Automotive API
  slug: open-ford-motor-automotive-api
- collection_type: open
  name: Ford Developer API
  slug: open-ford-motor-ford-api
common:
- group: commercial
  href: https://artifacts.apis.io/ford-motor/plans/ford-motor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ford-motor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ford-motor/rate-limits/ford-motor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ford-motor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ford-motor/finops/ford-motor-finops.yml
  title: ''
  type: FinOps
  url: finops/ford-motor-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ford.com/blog/
- group: company
  title: ''
  type: Website
  url: https://ford.com
- group: agent
  href: https://artifacts.apis.io/ford-motor/agentic-access/ford-motor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ford-motor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ford-motor/security/ford-motor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ford-motor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ford-motor/authentication/ford-motor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ford-motor-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ford
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ford-motor-company
description: Ford Motor Company is a global automotive manufacturer that designs, manufactures, markets, and services a full line of Ford trucks, cars, sport utility vehicles, electrified vehicles, and Lincoln luxury vehicles.
finops:
- has_sources: true
  method: generated
  name: Ford Motor Company Finops
  primary_unit: ''
  service_category: Connected Vehicle / Mobility
  slug: ford-motor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ford-motor.png
layout: provider
modified: '2026-10-06'
name: Ford Motor Company
nav: Providers
network: true
overview: 'Ford Motor Company publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: ford-motor Automotive API. Tagged areas include Fortune 100.


  The Ford Motor Company catalog on APIs.io includes 1 Spectral governance ruleset.


  Ford Motor Company''s developer surface includes engineering blog, authentication, and 8 more developer resources.'
plans:
- name: Ford Motor Company Plans Pricing
  plan_count: 2
  slug: ford-motor-plans-pricing
press:
- date: ''
  title: Ford Establishes New Product Creation and ...
  url: https://www.fromtheroad.ford.com/us/en/articles/2026/ford-establishes-product-creation-industrialization-organization
- date: ''
  title: Car shoppers are becoming increasingly reliant on artificial ...
  url: https://www.facebook.com/jalopnik/posts/car-shoppers-are-becoming-increasingly-reliant-on-artificial-intelligence-ford-p/1300015721982247/
- date: ''
  title: Ford launches Pro AI for multibillion-dollar commercial ...
  url: https://www.cnbc.com/2026/03/10/ford-pro-ai.html
- date: ''
  title: Ford to launch eyes-off driving system in 2028, automaker ...
  url: https://www.autonews.com/ford/an-ces-2026-ford-doug-field-panel-0107/
- date: ''
  title: 'Ford''s Simple Vision for Smart Tech: Make It for Everyone'
  url: https://www.fromtheroad.ford.com/us/en/articles/2026/ford-affordable-smart-vehicle-technology-strategy
random_paper: 19
rate_limits:
- limit_count: 2
  name: Ford Motor Company Rate Limits
  slug: ford-motor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Ford Motor Company API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: ford-motor-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 28.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.67
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 23.8
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ford-motor/ford-motor-2026-06-20T181422.png
security:
- kind: authentication
  name: Ford Motor Company Authentication
  slug: ford-motor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ford Motor Company Domain Security
  slug: ford-motor-domain-security
  summary_line: DMARC
slug: ford-motor
tags:
- Fortune 100
website: https://ford.com
---
