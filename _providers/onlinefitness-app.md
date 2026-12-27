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
- description: Fitness coaching platform API providing endpoints for workouts, clients, and payments.
  name: OnlineFitness API
  slug: onlinefitness-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/onlinefitness-app/plans/onlinefitness-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onlinefitness-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/onlinefitness-app/llms/onlinefitness-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onlinefitness-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/onlinefitness-app/well-known/onlinefitness-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onlinefitness-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/onlinefitness-app/hosts/onlinefitness-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onlinefitness-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/onlinefitness-app/vendors/onlinefitness-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onlinefitness-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://onlinefitness.app/signin
- group: auth
  href: https://artifacts.apis.io/onlinefitness-app/security/onlinefitness-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onlinefitness-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onlinefitness.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onlinefitness.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onlinefitness.app/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://onlinefitness.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://onlinefitness.app/handbook
coverage:
  checked: '2026-11-19'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://onlinefitness.app/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Online Fitness provides a cloud‑based personal training platform for fitness coaches and their clients. The service offers a mobile and web app where coaches can build workout plans, share exercise videos, communicate via chat, and manage client payments. It includes AI‑assisted program generation with integrations for ChatGPT and Claude, and a free tier for the first 100 coaches. The platform supports multiple languages and offers pricing plans for growing businesses.
image: https://onlinefitness.app/index.png
layout: provider
modified: '2026-11-19'
name: Online Fitness
nav: Providers
network: true
overview: 'Online Fitness is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Coaching, Software-as-a-Service, Health Tech, and Personal Training.


  Online Fitness'' developer surface includes pricing, documentation, and 10 more developer resources.'
plans:
- name: Online Fitness Plans Pricing
  plan_count: 3
  slug: onlinefitness-app-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 20.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Online Fitness Domain Security
  slug: onlinefitness-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onlinefitness-app
tags:
- Fitness
- Coaching
- Software-as-a-Service
- Health Tech
- Personal Training
website: https://onlinefitness.app/
---
