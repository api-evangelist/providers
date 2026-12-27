---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Dad Jokes (icanhazdadjoke) Agentic Access
  operation_count: 6
  slug: dad-jokes-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://icanhazdadjoke.com
  baseurl_source: spec
  conformant_ops: 1
  description: Slack and Discord integration endpoints
  name: Dad Jokes (icanhazdadjoke) Integrations API
  slug: dad-jokes-integrations-api
- baseURL: https://icanhazdadjoke.com
  baseurl_source: spec
  conformant_ops: 3
  description: Dad joke retrieval and search
  name: Dad Jokes (icanhazdadjoke) Jokes API
  slug: dad-jokes-jokes-api
artifact_total: 19
collections:
- collection_type: open
  name: icanhazdadjoke Integrations API
  slug: open-dad-jokes-integrations-api
- collection_type: open
  name: icanhazdadjoke Integrations Jokes API
  slug: open-dad-jokes-jokes-api
common:
- group: agent
  href: https://artifacts.apis.io/dad-jokes/agentic-access/dad-jokes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dad-jokes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dad-jokes/security/dad-jokes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dad-jokes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icanhazdadjoke.com/
- group: docs
  title: ''
  type: Documentation
  url: https://icanhazdadjoke.com/api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/brettlangdon
- group: other
  title: ''
  type: X
  url: https://twitter.com/icanhazdadjoke
- group: commercial
  href: https://artifacts.apis.io/dad-jokes/plans/dad-jokes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dad-jokes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dad-jokes/rate-limits/dad-jokes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dad-jokes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dad-jokes/finops/dad-jokes-finops.yml
  title: ''
  type: FinOps
  url: finops/dad-jokes-finops.yml
created: '2026-06-13'
description: icanhazdadjoke is a free REST API providing access to the internet's largest selection of dad jokes. It offers random joke retrieval, a searchable joke database, Slack slash command integration, Discord bot support, and plain-text or JSON responses — all with no authentication required.
examples:
- key_count: 1
  name: Graphql Query
  slug: graphql-query
- key_count: 1
  name: Graphql Response
  slug: graphql-response
- key_count: 3
  name: Random Joke Response
  slug: random-joke-response
- key_count: 9
  name: Search Jokes Response
  slug: search-jokes-response
- key_count: 3
  name: Slack Response
  slug: slack-response
finops:
- has_sources: false
  method: generated
  name: Dad Jokes (icanhazdadjoke) Finops
  primary_unit: ''
  service_category: ''
  slug: dad-jokes-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dad-jokes.png
json_schemas:
- name: JokeSearchResults
  property_count: 9
  slug: joke-search-results
- name: Joke
  property_count: 3
  slug: joke
- name: SlackResponse
  property_count: 3
  slug: slack-response
jsonld:
- class_count: 1
  name: Dad Jokes Context
  property_count: 11
  slug: dad-jokes-context
layout: provider
modified: '2026-06-13'
name: Dad Jokes (icanhazdadjoke)
nav: Providers
network: true
overview: 'Dad Jokes (icanhazdadjoke) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Integrations API and Jokes API. Tagged areas include Dad Jokes, Humor, Comedy, Random, and Jokes.


  The Dad Jokes (icanhazdadjoke) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dad Jokes (icanhazdadjoke)''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Dad Jokes (icanhazdadjoke) Plans Pricing
  plan_count: 1
  slug: dad-jokes-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Dad Jokes (icanhazdadjoke) Rate Limits
  slug: dad-jokes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dad Jokes (icanhazdadjoke) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: dad-jokes-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 55.9
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 22.4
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
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dad-jokes/dad-jokes-2026-06-20T175419.png
security:
- kind: domain-security
  name: Dad Jokes (icanhazdadjoke) Domain Security
  slug: dad-jokes-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: dad-jokes
tags:
- Dad Jokes
- Humor
- Comedy
- Random
- Jokes
- Slack
- Discord
website: https://icanhazdadjoke.com/
---
