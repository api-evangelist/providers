---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, unauthenticated CSV and JSON files at fixed URLs carrying Leo's pre-game NFL and NBA win probabilities, projected margins and totals (open until the game starts, then frozen), weekly NFL and dai
  name: Leo Open Sports Data Feed
  slug: leo-open-sports-data-feed
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ndhorizon-com/plans/ndhorizon-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ndhorizon-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ndhorizon-com/conventions/ndhorizon-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ndhorizon-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ndhorizon-com/authentication/ndhorizon-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ndhorizon-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ndhorizon-com/llms/ndhorizon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ndhorizon-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ndhorizon-com/hosts/ndhorizon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ndhorizon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ndhorizon-com/vendors/ndhorizon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ndhorizon-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://ndhorizon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ndhorizon.com/data-feed/
- group: auth
  href: https://artifacts.apis.io/ndhorizon-com/security/ndhorizon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ndhorizon-com-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://ndhorizon.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://ndhorizon.com/membership/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ndhorizon.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ndhorizon.com/privacy/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/flychico/lydiaslab
coverage:
  checked: '2026-12-16'
  detail: Leo publishes its sports data feed as static CSV/JSON files whose column schema is documented only in prose on ndhorizon.com/data-feed/, with no OpenAPI, JSON Schema or other machine-readable contract.
  evidence:
  - status: 200
    url: https://ndhorizon.com/data-feed/
  - status: 404
    url: https://ndhorizon.com/openapi.json
  - status: 200
    url: https://ndhorizon.com/data/predictions/nfl.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Leo by New Dawn Horizon (ND Horizon, operated by New Dawn Horizon Holding, LLC) is an independent sports analytics publisher producing transparent NFL, NBA and MLB win probabilities, team power ratings and officiating trend summaries built from open play-by-play data with no sportsbook lines as inputs. Its Leo Open Sports Data Feed publishes free, automatically updated CSV and JSON files at fixed URLs under a CC BY 4.0 license with no API key or login, aimed at rating aggregators, prediction trackers, journalists and researchers.
image: https://ndhorizon.com/img/leo-card.png
layout: provider
modified: '2026-12-16'
name: Leo by New Dawn Horizon
nav: Providers
network: true
overview: 'Leo by New Dawn Horizon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Sports Data, Predictions, NFL, and NBA.


  Leo by New Dawn Horizon''s developer surface includes authentication, documentation, pricing, and 11 more developer resources.'
plans:
- name: Leo by New Dawn Horizon Plans Pricing
  plan_count: 1
  slug: ndhorizon-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Leo by New Dawn Horizon Rate Limits
  slug: ndhorizon-com-rate-limits
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 13.3
      score: 15.7
      weight: 0.15
    base: 20.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Leo by New Dawn Horizon Authentication
  slug: ndhorizon-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Leo by New Dawn Horizon Domain Security
  slug: ndhorizon-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ndhorizon-com
tags:
- Sports
- Sports Data
- Predictions
- NFL
- NBA
- MLB
- Open Data
- Analytics
website: https://ndhorizon.com/
---
