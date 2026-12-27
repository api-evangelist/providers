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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Pantry Agentic Access
  operation_count: 9
  slug: pantry-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- baseURL: https://getpantry.cloud/apiv1
  baseurl_source: spec
  description: Baskets are containers of JSON data within a pantry
  name: Pantry Basket API
  slug: pantry-basket-api
- baseURL: https://getpantry.cloud/apiv1
  baseurl_source: spec
  description: Pantry account (account-level operations)
  name: Pantry API
  slug: pantry-pantry-api
artifact_total: 14
collections:
- collection_type: open
  name: Pantry Basket API
  slug: open-pantry-basket-api
- collection_type: open
  name: Basket Pantry API
  slug: open-pantry-pantry-api
- collection_type: open
  name: Pantry API
  slug: open-pantry
common:
- group: commercial
  href: https://artifacts.apis.io/pantry/plans/pantry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pantry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pantry/rate-limits/pantry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pantry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pantry/finops/pantry-finops.yml
  title: ''
  type: FinOps
  url: finops/pantry-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/imRohan/Pantry/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/imRohan/Pantry/releases
- group: agent
  href: https://artifacts.apis.io/pantry/agentic-access/pantry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pantry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pantry/security/pantry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pantry-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pantry-retail-inc
- group: company
  title: ''
  type: Website
  url: https://getpantry.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://getpantry.cloud/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/imRohan/Pantry
created: '2025-02-06'
description: Pantry is a free data storage service for developers that focuses on your development time, letting you build awesome things fast. It provides a simple cloud-based JSON data storage API.
finops:
- has_sources: false
  method: generated
  name: Pantry Finops
  primary_unit: request
  service_category: API
  slug: pantry-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pantry.png
json_schemas:
- name: Basket
  property_count: 3
  slug: basket
- name: Pantry
  property_count: 6
  slug: pantry
jsonld:
- class_count: 8
  name: Pantry Context
  property_count: 1
  slug: pantry-context
layout: provider
modified: '2026-09-16'
name: Pantry
nav: Providers
network: true
overview: 'Pantry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Basket API, and 1 more. Tagged areas include Data Storage, Developer Tools, and JSON.


  The Pantry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pantry''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Pantry Plans Pricing
  plan_count: 3
  slug: pantry-plans-pricing
press:
- date: ''
  title: Training Gets Real with Artificial Intelligence
  url: https://foodbanknews.org/training-gets-real-with-artificial-intelligence/
- date: ''
  title: Artificial Intelligence in Food Bank and Pantry Services
  url: https://www.mdpi.com/2072-6643/17/9/1461
- date: ''
  title: 'Future-Proofing Your Pantry: How AI Synthesizes Food ...'
  url: https://georgefox.cafebonappetit.com/future-proofing-your-pantry/
- date: ''
  title: Montgomery County Launches Advisory Council on ...
  url: https://www.montgomerycountypa.gov/CivicAlerts.asp?AID=4690
- date: ''
  title: Purdue professor uses AI technology to help food pantries
  url: https://www.purdueexponent.org/city_state/purdue-alex-psomas-indianapolis-artificial-intelligence/article_07b6cdae-a219-11ef-866e-17a294dc19fd.html
random_paper: 30
rate_limits:
- limit_count: 5
  name: Pantry Rate Limits
  slug: pantry-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Pantry — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: pantry-jsonschema-spectral-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.34
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 58.6
    developer_ergonomics: 20.9
    discoverability: 39.3
    operational_transparency: 26.2
  previous_composite: 26.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pantry/pantry-2026-06-20T191358.png
security:
- kind: domain-security
  name: Pantry Domain Security
  slug: pantry-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pantry
tags:
- Data Storage
- Developer Tools
- JSON
website: https://getpantry.cloud/
---
