---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Orangetheory Fitness developer portal
  name: Orangetheory API
  slug: orangetheory-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/orangetheoryfitness/llms/orangetheoryfitness-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orangetheoryfitness-llms.txt
- group: other
  href: https://artifacts.apis.io/orangetheoryfitness/hosts/orangetheoryfitness-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orangetheoryfitness-hosts.yml
- group: other
  href: https://artifacts.apis.io/orangetheoryfitness/vendors/orangetheoryfitness-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orangetheoryfitness-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orangetheoryfitness/security/orangetheoryfitness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orangetheoryfitness-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orangetheory.com
coverage:
  checked: '2026-12-17'
  detail: GraphQL endpoint https://portal.orangetheory.com/api/graphql returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://portal.orangetheory.com/api/graphql
  reason: auth-required
  state: gated
created: '2026-12-17'
description: Orangetheory Fitness is a global fitness franchise offering group interval‑training workouts that combine cardio and strength. Members use heart‑rate monitoring technology to personalize sessions, aiming for improved fitness, weight loss, and overall health. With over 1,500 studios worldwide, the brand emphasizes community, coaching, and data‑driven results.
image: https://cdn.prod.website-files.com/6629184900a2ef9802de6081/69e2611cbdc9a51e15bceca9_season-strength-hero.avif
layout: provider
modified: '2026-12-17'
name: Orangetheory Fitness
nav: Providers
network: true
overview: Orangetheory Fitness is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Health, Group-Workout, and Franchise.
random_paper: 27
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orangetheory Fitness Domain Security
  slug: orangetheoryfitness-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orangetheoryfitness
tags:
- Company
- Fitness
- Health
- Group-Workout
- Franchise
website: https://www.orangetheory.com
---
