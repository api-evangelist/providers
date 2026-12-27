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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/enpulsion/llms/enpulsion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enpulsion-llms.txt
- group: other
  href: https://artifacts.apis.io/enpulsion/hosts/enpulsion-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/enpulsion-hosts.yml
- group: other
  href: https://artifacts.apis.io/enpulsion/vendors/enpulsion-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/enpulsion-vendors.yml
- group: auth
  href: https://artifacts.apis.io/enpulsion/security/enpulsion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enpulsion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enpulsion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.enpulsion.com/developer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enpulsion.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enpulsion.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.enpulsion.com/newsroom/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.enpulsion.com/start-your-mission/
coverage:
  checked: '2026-12-01'
  detail: Developer pages load via JavaScript and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 301
    url: https://www.enpulsion.com/developer
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Enpulsion is a European space‑technology company that designs and manufactures advanced electric propulsion systems for small‑satellite missions. Their product line includes Nano R³, Micro R³, Nexus, Hall‑Effect Systems and a spacecraft mobility backbone, targeting CubeSats, microsats and larger payloads. Enpulsion aims to industrialize in‑space mobility, offering high‑efficiency, low‑thrust propulsion for orbit raising, station‑keeping and de‑orbiting, while providing extensive technical documentation, data sheets, white papers and a customer portal for mission planning.
image: https://www.enpulsion.com/wp-content/uploads/enpulsion-news-featured-image.webp
layout: provider
modified: '2026-12-01'
name: Enpulsion
nav: Providers
network: true
overview: 'Enpulsion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space Tech, Propulsion, Satellite, and Small Sat.


  Enpulsion''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enpulsion Domain Security
  slug: enpulsion-domain-security
  summary_line: TLSv1.3 · HSTS
slug: enpulsion
tags:
- Company
- Space Tech
- Propulsion
- Satellite
- Small Sat
website: https://www.enpulsion.com/
---
