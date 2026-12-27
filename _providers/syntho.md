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
- description: Syntho provides synthetic data generation services
  name: Syntho API
  slug: syntho-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/syntho/llms/syntho-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syntho-llms.txt
- group: agent
  href: https://artifacts.apis.io/syntho/well-known/syntho-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syntho-well-known.yml
- group: other
  href: https://artifacts.apis.io/syntho/hosts/syntho-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syntho-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syntho.com/terms-conditions/
- group: start
  title: ''
  type: SignUp
  url: https://app.syntho.com/auth/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syntho.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://syntho.com/blog
- group: auth
  href: https://artifacts.apis.io/syntho/security/syntho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syntho-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syntho.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found despite probing known hosts.
  evidence:
  - status: 200
    url: https://app.syntho.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: 'Syntho is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-17'
name: Syntho
nav: Providers
network: true
overview: 'Syntho is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music Production, Online Courses, Track Feedback, Community, and Live Classrooms.


  Syntho''s developer surface includes signup flow, engineering blog, and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 19.5
      score: 12.9
      weight: 0.15
    base: 11.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Syntho Domain Security
  slug: syntho-domain-security
  summary_line: TLSv1.3 · HSTS
slug: syntho
tags:
- Music Production
- Online Courses
- Track Feedback
- Community
- Live Classrooms
- Gift Cards
website: https://syntho.com
---
