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
- group: company
  title: ''
  type: Website
  url: https://knotel.com
- group: company
  title: ''
  type: About
  url: https://knotel.com/about
- group: company
  title: ''
  type: Blog
  url: https://knotel.com/knoteworthy
- group: agent
  href: https://artifacts.apis.io/knotel/llms/knotel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knotel-llms.txt
- group: agent
  href: https://artifacts.apis.io/knotel/well-known/knotel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knotel-well-known.yml
- group: auth
  href: https://artifacts.apis.io/knotel/security/knotel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knotel-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/knotel/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/knotel/
created: '2026-07-17'
description: Knotel is a flexible workspace and managed office provider that designs, builds, and operates tailored office space for companies across a global network of locations including Amsterdam, Austin, Berlin, London, Miami, and Paris (through its Deskeo partner). Its business is organized around managed office experiences, member work clubs such as Wyncatcher and Old Sessions House, and a services arm covering design and delivery, fit-out, furniture, amenity and hospitality, workplace strategy, technology and AV, catering, and day-to-day workplace operations. Knotel also works directly with brokers and with building owners who want space leased and operated on their behalf. Knotel is a real estate services business and publishes no public developer API, SDKs, or developer portal; its member-facing mobile app is a white-labeled deployment of the Spacebring coworking platform. The one machine-readable surface it does publish is an llms.txt describing its site for AI agents, alongside
  a robots.txt that explicitly permits the major AI crawlers.
image: https://knotel.directus.app/assets/5cb99fe6-9366-4c78-9481-1f9ca5cc0681.jpg
layout: provider
modified: '2026-07-19'
name: Knotel
nav: Providers
network: true
overview: 'Knotel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Commercial Real Estate, Flexible Workspace, and Managed Office.


  Knotel''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knotel/knotel-2026-07-25T224057.png
security:
- kind: domain-security
  name: Knotel Domain Security
  slug: knotel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: knotel
tags:
- Company
- Real Estate
- Commercial Real Estate
- Flexible Workspace
- Managed Office
- Co-Working
- Workplace Services
- PropTech
website: https://knotel.com
---
