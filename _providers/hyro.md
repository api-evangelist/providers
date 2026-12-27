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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  title: ''
  type: Successor
  url: https://www.hyro.ai/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/airbudtechnologiesinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyroai
- group: company
  title: ''
  type: Blog
  url: https://www.hyro.ai/blog/
- group: agent
  href: https://artifacts.apis.io/hyro/well-known/hyro-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/hyro-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/hyro/plans/hyro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyro/rate-limits/hyro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyro-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/hyro/regulatory/hyro-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/hyro-regulatory-posture.yml
- group: auth
  href: https://artifacts.apis.io/hyro/security/hyro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyro-domain-security.yml
- group: design
  href: https://artifacts.apis.io/hyro/lifecycle/hyro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hyro-lifecycle.yml
- group: operate
  title: Hyro AI Status
  type: StatusPage
  url: https://status.hyro.ai
- group: company
  title: ''
  type: Website
  url: https://hyro.ai
created: '2026-07-17'
description: Hyro is a responsible AI-powered conversational and agentic communications platform, best known for deploying AI assistants and voice/chat agents for large healthcare systems as well as other regulated enterprises. Its platform automates patient and customer engagement across web, SMS, and voice channels — handling tasks such as appointment management, IT help-desk requests, call routing, and answering high-volume repetitive questions — using a knowledge-graph-driven natural language engine positioned around explainability and control. Hyro is headquartered in New York and is backed by Norwest Venture Partners. At enrichment time Hyro exposes no public developer API or OpenAPI specification; its public technical surface consists of a customer product dashboard (docs.hyro.ai) and a live operational status page (status.hyro.ai). This profile was surfaced from the Norwest portfolio and enriched from verifiable public signals only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyro.png
layout: provider
modified: '2026-07-19'
name: Hyro
nav: Providers
network: true
overview: 'Hyro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Conversational AI, AI Agents, and Healthcare.


  Hyro''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Hyro Plans Pricing
  plan_count: 0
  slug: hyro-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Hyro Rate Limits
  slug: hyro-rate-limits
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.55
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyro/hyro-2026-07-25T221939.png
security:
- kind: domain-security
  name: Hyro Domain Security
  slug: hyro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyro
tags:
- Company
- Artificial Intelligence
- Conversational AI
- AI Agents
- Healthcare
- Patient Engagement
- Customer Communication
- Voice
website: https://hyro.ai
---
