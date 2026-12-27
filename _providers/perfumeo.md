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
- group: auth
  href: https://artifacts.apis.io/perfumeo/security/perfumeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perfumeo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perfumeo-ai.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perfumeo
coverage:
  checked: '2026-08-26'
  detail: The domain Perfumeo itself publishes as its website, perfumeo-ai.com, was re-registered on 2026-06-12 behind a Dynadot privacy proxy on domain-parking nameservers and now answers a JS bot-challenge and then a "Coming Soon" holding page, with wildcard DNS and an HTTP catch-all that returns an identical 200 HTML shell for every path and every subdomain including invented ones.
  evidence:
  - status: 200
    url: https://perfumeo-ai.com/
  - status: 200
    url: https://perfumeo-ai.com/openapi.json
  - status: 200
    url: https://perfumeo-ai.com/.well-known/agent-card.json
  - status: 404
    url: https://github.com/perfumeo
  - status: 404
    url: https://registry.npmjs.org/perfumeo
  - status: 200
    url: https://www.linkedin.com/company/perfumeo
  reason: defunct
  state: none
created: '2026-08-26'
description: 'Perfumeo (Perfumeo(R)) is a consumer-hardware startup that built an AI-driven smart-home fragrance diffuser — a connected device holding scent capsules that its companion mobile app uses to adapt diffusion to the user''s mood. The company describes itself as combining AI, data science, "green mechatronics" and green chemistry, and states it was founded in Paris in July 2021 and relocated to Cupertino, California in April 2023. It is an end-user product company: no public API, SDK, developer portal, webhook surface or machine-readable contract has ever been published, and none was found in this pass. As of 2026-08-26 the domain the company itself lists as its website, www.perfumeo-ai.com, no longer belongs to it — WHOIS shows the domain was created 2026-06-12 under a Dynadot privacy proxy on domain-parking nameservers, and it now serves a bot-challenge interstitial followed by a "Coming Soon" holding page. The company''s LinkedIn page remains up and lists a headcount of one.'
layout: provider
modified: '2026-08-26'
name: Perfumeo
nav: Providers
network: true
overview: Perfumeo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Hardware, IoT, Smart Home, and Artificial Intelligence.
random_paper: 27
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perfumeo/perfumeo-2026-10-11T191757.png
security:
- kind: domain-security
  name: Perfumeo Domain Security
  slug: perfumeo-domain-security
  summary_line: no transport/DNS hardening detected
slug: perfumeo
tags:
- Company
- Consumer Hardware
- IoT
- Smart Home
- Artificial Intelligence
- Fragrance
- Consumer Products
- Mobile App
website: https://perfumeo-ai.com/
---
