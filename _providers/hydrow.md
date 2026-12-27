---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://hydrow.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hydrow.com/
- group: operate
  title: ''
  type: Support
  url: https://support.hydrow.com/s/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TrueRowing
- group: commercial
  title: ''
  type: Pricing
  url: https://support.hydrow.com/s/article/Hydrow-membership-pricing-1651497389211
- group: design
  href: https://artifacts.apis.io/hydrow/lifecycle/hydrow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hydrow-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/hydrow/packages/hydrow-packages.yml
  title: ''
  type: Packages
  url: packages/hydrow-packages.yml
- group: agent
  href: https://artifacts.apis.io/hydrow/llms/hydrow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydrow-llms.txt
- group: design
  href: https://artifacts.apis.io/hydrow/errors/hydrow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hydrow-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/hydrow/rate-limits/hydrow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hydrow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hydrow/plans/hydrow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hydrow-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/hydrow/security/hydrow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydrow-domain-security.yml
- group: design
  href: https://artifacts.apis.io/hydrow/conformance/hydrow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hydrow-conformance.yml
coverage:
  checked: '2026-08-22'
  detail: 'Hydrow ships software only as an end-user product: contract discovery reached its two real production backends and found nothing published on either — every OpenAPI, Swagger, GraphQL, /.well-known/ and agent-card path on v2.api.prod.hydrow-external.net returns a genuine JSON 404 matching the control path, while v1.api.prod.hydrow-external.net answers a blanket 401 — and its developer-shaped hostnames (api./developer./docs.hydrow.com) exist only as a Vercel wildcard DNS record that never completes a TLS handshake.'
  evidence:
  - status: 404
    url: https://v2.api.prod.hydrow-external.net/openapi.json
  - status: 404
    url: https://v2.api.prod.hydrow-external.net/.well-known/agent-card.json
  - status: 401
    url: https://v1.api.prod.hydrow-external.net/api-docs
  - status: 429
    url: https://hydrow.com/llms.txt
  - status: 404
    url: https://registry.npmjs.org/hydrow
  - status: 200
    url: https://github.com/TrueRowing
  - status: 200
    url: https://status.hydrow.com/api/v2/summary.json
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Hydrow (legally True Rowing, Inc., Boston, Massachusetts) is a connected-fitness hardware company that makes the Hydrow indoor rowing machine and the LYQUID strength-training platform, sold with a subscription to a library of live and on-demand athlete-led workouts filmed on real water. Members interact with Hydrow through its rower touchscreens and the Hydrow iOS/Android companion apps, which sync workout summaries outward to Strava and Apple Health. Hydrow operates a real production backend for those apps, but publishes no public developer program, no API reference, no OpenAPI or other machine-readable contract, and no first-party SDK in any package registry; its developer-facing subdomains do not resolve to a service. Its public machine-readable surface is limited to an Atlassian Statuspage.
image: https://avatars.githubusercontent.com/u/34552552?v=4
layout: provider
modified: '2026-08-22'
name: Hydrow
nav: Providers
network: true
overview: 'Hydrow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Connected Fitness, Consumer Hardware, Rowing, and Fitness.


  Hydrow''s developer surface includes support, pricing, and 11 more developer resources.'
plans:
- name: Hydrow Plans Pricing
  plan_count: 0
  slug: hydrow-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Hydrow Rate Limits
  slug: hydrow-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 8.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 7.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hydrow/hydrow-2026-09-02T145814.png
security:
- kind: domain-security
  name: Hydrow Domain Security
  slug: hydrow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hydrow
tags:
- Company
- Connected Fitness
- Consumer Hardware
- Rowing
- Fitness
- Wellness
- Health
- Streaming Media
- Subscription
- IoT
website: https://hydrow.com/
---
