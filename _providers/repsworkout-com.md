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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented on Reps website guides page
  name: Reps API
  slug: reps-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/repsworkout-com/conformance/repsworkout-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/repsworkout-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/repsworkout-com/llms/repsworkout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repsworkout-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/repsworkout-com/well-known/repsworkout-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/repsworkout-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/repsworkout-com/hosts/repsworkout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/repsworkout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/repsworkout-com/vendors/repsworkout-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/repsworkout-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/repsworkout-com/security/repsworkout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repsworkout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repsworkout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://repsworkout.com/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repsworkout.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repsworkout.com/terms
- group: operate
  title: ''
  type: Support
  url: https://repsworkout.com/help
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found despite probing documented endpoints.
  evidence:
  - status: 200
    url: https://repsworkout.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Reps is a free offline workout tracker for iPhone and Android that lets users log gym workouts without needing an account. It offers AI coaching, multi‑language support, and sync options via an optional cloud backup. The app emphasizes privacy, storing data locally by default and providing clear data‑deletion controls. Users can track sets, reps, weights, and view exercise demos, with features like timers, progress charts, and exportable logs.
image: https://repsworkout.com/assets/og-image.png
layout: provider
modified: '2026-11-23'
name: Reps
nav: Providers
network: true
overview: 'Reps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Health, Mobile App, Workout Tracker, and Artificial Intelligence.


  Reps'' developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reps Domain Security
  slug: repsworkout-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: repsworkout-com
tags:
- Fitness
- Health
- Mobile App
- Workout Tracker
- Artificial Intelligence
website: https://repsworkout.com/
---
