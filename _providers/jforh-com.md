---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/jforh-com/plans/jforh-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jforh-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/jforh-com/llms/jforh-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jforh-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jforh-com/well-known/jforh-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jforh-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jforh-com/hosts/jforh-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jforh-com-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://jforh.com/devices/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://jforh.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jforh.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jforh.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://jforh.com/help
- group: start
  title: ''
  type: SignUp
  url: https://jforh.com/signup
- group: start
  title: ''
  type: Login
  url: https://jforh.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://jforh.com/devices/guides
- group: docs
  title: ''
  type: Documentation
  url: https://jforh.com/diabetes
- group: auth
  href: https://artifacts.apis.io/jforh-com/security/jforh-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jforh-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jforh.com/
coverage:
  checked: '2026-11-13'
  detail: Provider documentation is HTML only with no publicly available OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://jforh.com/devices/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: JourneyForHealth (jforh.com) is a global health platform that enables patients to compare medical procedure costs across more than 30 countries, manage chronic conditions like diabetes with AI‑powered tools, and book treatment journeys including travel, accommodation, and post‑operative care. The service connects users with JCI‑accredited hospitals and verified providers, offering transparent pricing, concierge support, and a comprehensive knowledge base of conditions, breakthroughs, and health articles.
image: https://jforh.com/og-flagship-home.png
layout: provider
modified: '2026-11-12'
name: JourneyForHealth
nav: Providers
network: true
overview: 'JourneyForHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Medical Tourism, Diabetes, Artificial Intelligence, and Global.


  JourneyForHealth''s developer surface includes documentation, pricing, support, signup flow, and 11 more developer resources.'
plans:
- name: JourneyForHealth Plans Pricing
  plan_count: 6
  slug: jforh-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 12.1
      score: 13.2
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jforh-com/jforh-com-2026-12-08T221735.png
security:
- kind: domain-security
  name: JourneyForHealth Domain Security
  slug: jforh-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jforh-com
tags:
- Health
- Medical Tourism
- Diabetes
- Artificial Intelligence
- Global
website: https://jforh.com/
---
