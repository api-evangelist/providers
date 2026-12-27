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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Superhero API Agentic Access
  operation_count: 8
  slug: superhero-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://superheroapi.com/api.php
  baseurl_source: declared
  description: Retrieve full or partial character data by numeric ID.
  name: Superhero API Characters API
  slug: superhero-characters-api
- baseURL: https://superheroapi.com/api.php
  baseurl_source: declared
  description: Search for characters by name.
  name: Superhero API Search API
  slug: superhero-search-api
artifact_total: 15
collections:
- collection_type: open
  name: Superhero Characters API
  slug: open-superhero-characters-api
- collection_type: open
  name: Superhero Characters Search API
  slug: open-superhero-search-api
common:
- group: agent
  href: https://artifacts.apis.io/superhero/agentic-access/superhero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superhero-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/superhero/security/superhero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superhero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.superheroapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.superheroapi.com/api.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/topics/superheroapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/
- group: company
  title: ''
  type: Blog
  url: https://www.superheroapi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.superheroapi.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.superheroapi.com/
- group: other
  title: ''
  type: X
  url: https://x.com/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/superhero/refs/heads/main/plans/superhero-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/superhero/refs/heads/main/rate-limits/superhero-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/superhero/refs/heads/main/finops/superhero-finops.yml
created: '2026-06-13'
description: The Superhero API is a quantified and programmatically accessible data source of superheroes and villains from across comic book universes. It provides comprehensive character data for 731 heroes and villains including power stats, biography, appearance, work, connections, and image data from Marvel, DC, and other publishers. Developers authenticate via an API access token obtained through GitHub login and query characters by ID or name.
examples:
- key_count: 9
  name: Batman
  slug: batman
- key_count: 3
  name: Search Results
  slug: search-results
- key_count: 9
  name: Spider Man
  slug: spider-man
finops:
- has_sources: false
  method: generated
  name: Superhero API Finops
  primary_unit: request
  service_category: API
  slug: superhero-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superhero.png
json_schemas:
- name: Character
  property_count: 9
  slug: character
jsonld:
- class_count: 18
  name: context Context
  property_count: 16
  slug: context
layout: provider
modified: '2026-06-13'
name: Superhero API
nav: Providers
network: true
overview: 'Superhero API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Characters API and Search API. Tagged areas include Superheroes, Comics, Characters, Marvel, and DC Comics.


  The Superhero API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Superhero API''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Superhero API Plans Pricing
  plan_count: 1
  slug: superhero-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Superhero API Rate Limits
  slug: superhero-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Superhero API — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: superhero-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    base: 31.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 65.2
    catalog_earned_first_party: 0.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 65.5
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 31.0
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
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/superhero/superhero-2026-06-20T194712.png
security:
- kind: domain-security
  name: Superhero API Domain Security
  slug: superhero-domain-security
  summary_line: TLSv1.3 · DMARC
slug: superhero
tags:
- Superheroes
- Comics
- Characters
- Marvel
- DC Comics
- Entertainment
- Open Data
website: https://www.superheroapi.com/
---
