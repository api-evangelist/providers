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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: New York Public Library What's On The Menu Agentic Access
  operation_count: 9
  slug: new-york-public-library-whats-on-the-menu-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: http://api.menus.nypl.org
  baseurl_source: declared
  description: Dish records appearing across menus.
  name: New York Public Library What's On The Menu Dishes API
  slug: new-york-public-library-whats-on-the-menu-dishes-api
- baseURL: http://api.menus.nypl.org
  baseurl_source: declared
  description: Historical menu records and pages.
  name: New York Public Library What's On The Menu Menus API
  slug: new-york-public-library-whats-on-the-menu-menus-api
artifact_total: 21
collections:
- collection_type: open
  name: NYPL What's On The Menu Dishes API
  slug: open-new-york-public-library-whats-on-the-menu-dishes-api
- collection_type: open
  name: NYPL What's On The Menu Dishes Menus API
  slug: open-new-york-public-library-whats-on-the-menu-menus-api
common:
- group: commercial
  href: https://artifacts.apis.io/new-york-public-library-whats-on-the-menu/plans/new-york-public-library-whats-on-the-menu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/new-york-public-library-whats-on-the-menu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/new-york-public-library-whats-on-the-menu/rate-limits/new-york-public-library-whats-on-the-menu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/new-york-public-library-whats-on-the-menu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/new-york-public-library-whats-on-the-menu/finops/new-york-public-library-whats-on-the-menu-finops.yml
  title: ''
  type: FinOps
  url: finops/new-york-public-library-whats-on-the-menu-finops.yml
- group: agent
  href: https://artifacts.apis.io/new-york-public-library-whats-on-the-menu/agentic-access/new-york-public-library-whats-on-the-menu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/new-york-public-library-whats-on-the-menu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/new-york-public-library-whats-on-the-menu/security/new-york-public-library-whats-on-the-menu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-york-public-library-whats-on-the-menu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/new-york-public-library-whats-on-the-menu/authentication/new-york-public-library-whats-on-the-menu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/new-york-public-library-whats-on-the-menu-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NYPL
- group: company
  title: ''
  type: Website
  url: https://www.nypl.org/research/support/whats-on-the-menu
- group: docs
  title: ''
  type: Documentation
  url: http://nypl.github.io/menus-api/
- group: other
  title: ''
  type: DataDictionary
  url: http://curatingmenus.org/data_dictionary/
created: '2024-11-14'
description: The New York Public Library's What's On The Menu project is a crowdsourced digital collection of over 17,000 historical restaurant menus from the New York City area dating back to the 1850s, with more than 1.3 million transcribed dishes. The dataset is modeled as four related entities (Menu, MenuPage, MenuItem, Dish) and distributed as bulk CSV downloads. A companion HTTP API formerly provided programmatic access to menus, pages, and dishes; the live site and api.menus.nypl.org were retired in January 2025, but the crowdsourced dataset remains available as a gzip archive on Amazon S3 alongside a data dictionary.
examples:
- key_count: 9
  name: New York Public Library What's On The Menu Dish Example
  slug: new-york-public-library-whats-on-the-menu-dish-example
- key_count: 20
  name: New York Public Library What's On The Menu Menu Example
  slug: new-york-public-library-whats-on-the-menu-menu-example
- key_count: 9
  name: New York Public Library What's On The Menu Menu Item Example
  slug: new-york-public-library-whats-on-the-menu-menu-item-example
- key_count: 7
  name: New York Public Library What's On The Menu Menu Page Example
  slug: new-york-public-library-whats-on-the-menu-menu-page-example
finops:
- has_sources: false
  method: generated
  name: New York Public Library What's On The Menu Finops
  primary_unit: request
  service_category: API
  slug: new-york-public-library-whats-on-the-menu-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/new-york-public-library-whats-on-the-menu.png
json_schemas:
- name: Dish
  property_count: 9
  slug: new-york-public-library-whats-on-the-menu-dish
- name: MenuItem
  property_count: 9
  slug: new-york-public-library-whats-on-the-menu-menu-item
- name: MenuPage
  property_count: 7
  slug: new-york-public-library-whats-on-the-menu-menu-page
- name: Menu
  property_count: 20
  slug: new-york-public-library-whats-on-the-menu-menu
json_structures:
- name: New York Public Library What's On The Menu Dataset Structure
  property_count: 4
  slug: new-york-public-library-whats-on-the-menu-dataset-structure
jsonld:
- class_count: 26
  name: New York Public Library Whats On The Menu Context
  property_count: 21
  slug: new-york-public-library-whats-on-the-menu-context
layout: provider
modified: '2026-06-03'
name: New York Public Library What's On The Menu
nav: Providers
network: true
overview: 'New York Public Library What''s On The Menu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Dishes API and Menus API. Tagged areas include Library, Menus, Restaurant, History, and Open Data.


  The New York Public Library What''s On The Menu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  New York Public Library What''s On The Menu''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: New York Public Library What's On The Menu Plans Pricing
  plan_count: 3
  slug: new-york-public-library-whats-on-the-menu-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: New York Public Library What's On The Menu Rate Limits
  slug: new-york-public-library-whats-on-the-menu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: New York Public Library What's On The Menu — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: new-york-public-library-whats-on-the-menu-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 18.4
      score: 13.5
      weight: 0.15
    base: 31.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.08
  coverage:
    artifact_dirs: 18
    catalog_earned: 70.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 61.5
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/new-york-public-library-whats-on-the-menu/new-york-public-library-whats-on-the-menu-2026-06-20T190231.png
security:
- kind: authentication
  name: New York Public Library What's On The Menu Authentication
  slug: new-york-public-library-whats-on-the-menu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: New York Public Library What's On The Menu Domain Security
  slug: new-york-public-library-whats-on-the-menu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: new-york-public-library-whats-on-the-menu
tags:
- Library
- Menus
- Restaurant
- History
- Open Data
- Food
- Datasets
- Cultural Heritage
website: https://www.nypl.org/research/support/whats-on-the-menu
---
