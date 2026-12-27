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
    markdown_negotiation: true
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
  score: 15.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/cavela/plans/cavela-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cavela-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cavela/llms/cavela-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cavela-llms.txt
- group: agent
  href: https://artifacts.apis.io/cavela/well-known/cavela-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cavela-well-known.yml
- group: other
  href: https://artifacts.apis.io/cavela/hosts/cavela-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cavela-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cavela.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cavela.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://cavela.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://cavela.com/blog
- group: auth
  href: https://artifacts.apis.io/cavela/security/cavela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cavela-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cavela.com
coverage:
  checked: '2026-12-14'
  detail: The main website is a JavaScript‑rendered single‑page app with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://cavela.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Cavela delivers end-to-end managed manufacturing for consumer brands, handling factory sourcing, sample creation, quality assurance, production, and freight logistics through a single dedicated team. The company enables brands to streamline product development and scale manufacturing efficiently, offering transparent pricing, real-time tracking, and compliance with industry standards. Founded with backing from Susa Ventures, Cavela aims to simplify the complex supply chain for modern retail and e‑commerce businesses.
image: https://framerusercontent.com/images/9JN9nuHLW3PfkMbKk8wk6vEwV4.png
layout: provider
modified: '2026-12-13'
name: Cavela
nav: Providers
network: true
overview: 'Cavela is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Supply Chain, B2B, E-Commerce, and Software-as-a-Service.


  Cavela''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Cavela Plans Pricing
  plan_count: 0
  slug: cavela-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cavela Domain Security
  slug: cavela-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cavela
tags:
- Manufacturing
- Supply Chain
- B2B
- E-Commerce
- Software-as-a-Service
- Company
website: https://cavela.com
---
