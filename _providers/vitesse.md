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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vitesse/plans/vitesse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vitesse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vitesse/rate-limits/vitesse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vitesse-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://vitesseautomation.com
- group: start
  title: ''
  type: SignUp
  url: https://app.vitesse.dev
- group: operate
  title: ''
  type: Support
  url: https://vitesseautomation.com/contact
- group: auth
  href: https://artifacts.apis.io/vitesse/security/vitesse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitesse-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vitesse/llms/vitesse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vitesse-llms.txt
- group: other
  href: https://artifacts.apis.io/vitesse/well-known/vitesse-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/vitesse-robots.txt
coverage:
  checked: '2026-08-17'
  detail: Vitesse ships its physical-AI automation platform only as an end-user product — a login-gated React application at app.vitesse.dev plus on-premise edge controllers — and its eight-URL sitemap contains no docs, API, developer or pricing page at all; the two product backends found in the app bundle (fleet.vitesse.dev, conversations.vitesse.dev) publish no specification and return the identical status for a nonsense control path as for every real one, so no developer API is marketed, documented, or provably present.
  evidence:
  - status: 404
    url: https://vitesseautomation.com/developers
  - status: 404
    url: https://vitesseautomation.com/docs
  - status: 200
    url: https://vitesseautomation.com/sitemap.xml
  - status: 404
    url: https://fleet.vitesse.dev/openapi.json
  - status: 401
    url: https://conversations.vitesse.dev/openapi.json
  - status: 404
    url: https://vitesseautomation.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Vitesse is a universal physical-AI platform for industrial machines, founded by the team behind Tesla's "Model 3 automation hell" fix alongside leaders from SpaceX, Siemens, and Safran. It connects any machine - Siemens, Allen-Bradley, Fanuc, KUKA, ABB, and legacy PLCs - through 135 native OT connectors, generates control logic from a natural-language description of a process (up to 15x faster than traditional PLC programming), and runs the full stack at the edge on purpose-built industrial controllers with no cloud required. The platform layers hardware, live data dashboards and SCADA views, interoperability, physical AI, and zero-trust OT/IT cybersecurity (NIS2 and NIST aligned) into one stack, with real-time browser-based monitoring across 800,000+ machine hours. The company traded as Full Speed Automation and renamed to Vitesse Automation after acquiring Niagara Tech; the legacy fullspeedautomation.com domain no longer resolves over TLS. Vitesse exposes a marketing website
  and a login-gated product application at app.vitesse.dev; as of August 2026 it publishes no public developer API, OpenAPI/AsyncAPI/GraphQL specification, SDK, webhooks, developer portal, or pricing page, and serves no /.well-known discovery documents.
image: https://vitesseautomation.com/images/og-image.jpg
layout: provider
modified: '2026-08-17'
name: Vitesse
nav: Providers
network: true
overview: 'Vitesse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Industrial Automation, Operational Technology, and Manufacturing.


  Vitesse''s developer surface includes signup flow, support, and 6 more developer resources.'
plans:
- name: Vitesse Plans Pricing
  plan_count: 0
  slug: vitesse-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Vitesse Rate Limits
  slug: vitesse-rate-limits
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vitesse/vitesse-2026-09-02T170119.png
security:
- kind: domain-security
  name: Vitesse Domain Security
  slug: vitesse-domain-security
  summary_line: TLSv1.3
slug: vitesse
tags:
- Company
- Physical AI
- Industrial Automation
- Operational Technology
- Manufacturing
- IoT
- Edge Computing
- SCADA
- PLC
- Robotics
- Cybersecurity
- Interoperability
website: https://vitesseautomation.com
---
