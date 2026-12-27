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
    pagination_ratio: partial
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
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Highlightly Agentic Access
  operation_count: 24
  slug: highlightly-agentic-access
  summary_line: 24 operations
api_count: 1
apis:
- baseURL: https://sports.highlightly.net
  baseurl_source: declared
  description: The Catalog API from Highlightly — 4 operation(s) for catalog.
  name: Highlightly Catalog API
  slug: highlightly-catalog-api
- baseURL: https://sports.highlightly.net
  baseurl_source: declared
  description: The Highlights API from Highlightly — 3 operation(s) for highlights.
  name: Highlightly Highlights API
  slug: highlightly-highlights-api
- baseURL: https://sports.highlightly.net
  baseurl_source: declared
  description: The Matches API from Highlightly — 6 operation(s) for matches.
  name: Highlightly Matches API
  slug: highlightly-matches-api
- baseURL: https://sports.highlightly.net
  baseurl_source: declared
  description: The Odds API from Highlightly — 3 operation(s) for odds.
  name: Highlightly Odds API
  slug: highlightly-odds-api
- baseURL: https://sports.highlightly.net
  baseurl_source: declared
  description: The Standings API from Highlightly — 1 operation(s) for standings.
  name: Highlightly Standings API
  slug: highlightly-standings-api
- baseURL: https://sports.highlightly.net
  baseurl_source: declared
  description: The Statistics API from Highlightly — 5 operation(s) for statistics.
  name: Highlightly Statistics API
  slug: highlightly-statistics-api
- baseURL: https://sports.highlightly.net
  baseurl_source: declared
  description: The Teams API from Highlightly — 2 operation(s) for teams.
  name: Highlightly Teams API
  slug: highlightly-teams-api
artifact_total: 22
collections:
- collection_type: open
  name: Highlightly Sports Catalog API
  slug: open-highlightly-catalog-api
- collection_type: open
  name: Highlightly Sports Catalog Highlights API
  slug: open-highlightly-highlights-api
- collection_type: open
  name: Highlightly Sports Catalog Matches API
  slug: open-highlightly-matches-api
- collection_type: open
  name: Highlightly Sports Catalog Odds API
  slug: open-highlightly-odds-api
- collection_type: open
  name: Highlightly Sports Catalog Standings API
  slug: open-highlightly-standings-api
- collection_type: open
  name: Highlightly Sports Catalog Statistics API
  slug: open-highlightly-statistics-api
- collection_type: open
  name: Highlightly Sports Catalog Teams API
  slug: open-highlightly-teams-api
- collection_type: open
  name: Highlightly
  slug: open-highlightly
common:
- group: company
  title: ''
  type: Blog
  url: https://highlightly.net/blogs
- group: agent
  href: https://artifacts.apis.io/highlightly/agentic-access/highlightly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/highlightly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/highlightly/security/highlightly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highlightly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/highlightly/authentication/highlightly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/highlightly-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/highlightly
- group: company
  title: ''
  type: Website
  url: https://highlightly.net/
- group: docs
  title: ''
  type: Documentation
  url: https://highlightly.net/sport-api/documentation/
- group: commercial
  href: https://artifacts.apis.io/highlightly/plans/highlightly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/highlightly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/highlightly/rate-limits/highlightly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/highlightly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/highlightly/finops/highlightly-finops.yml
  title: ''
  type: FinOps
  url: finops/highlightly-finops.yml
created: '2026-06-25'
description: Highlightly is a real-time sports data and highlights API covering football, basketball, American football, hockey, baseball, cricket, rugby, volleyball, and handball across 950+ leagues. Its REST APIs serve live scores, matches, standings, team and player statistics, head-to-head records, odds, and on-demand video highlight clips, available directly via highlightly.net hosts or through RapidAPI.
finops:
- has_sources: true
  method: generated
  name: Highlightly Finops
  primary_unit: ''
  service_category: Analytics and Data
  slug: highlightly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/highlightly.png
layout: provider
modified: '2026-10-06'
name: Highlightly
nav: Providers
network: true
overview: 'Highlightly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Highlights API, Matches API, and 4 more. Tagged areas include Sports, Sports Data, Live Scores, Odds, and Highlights.


  The Highlightly catalog on APIs.io includes 1 Spectral governance ruleset.


  Highlightly''s developer surface includes engineering blog, authentication, documentation, and 7 more developer resources.'
plans:
- name: Highlightly Plans Pricing
  plan_count: 4
  slug: highlightly-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 7
  name: Highlightly Rate Limits
  slug: highlightly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Highlightly API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: highlightly-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 29.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.89
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/highlightly/highlightly-2026-07-25T221204.png
security:
- kind: authentication
  name: Highlightly Authentication
  slug: highlightly-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Highlightly Domain Security
  slug: highlightly-domain-security
  summary_line: TLSv1.3 · HSTS
slug: highlightly
tags:
- Sports
- Sports Data
- Live Scores
- Odds
- Highlights
website: https://highlightly.net/
---
