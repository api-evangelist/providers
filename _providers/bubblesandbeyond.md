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
  href: https://artifacts.apis.io/bubblesandbeyond/llms/bubblesandbeyond-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bubblesandbeyond-llms.txt
- group: other
  href: https://artifacts.apis.io/bubblesandbeyond/hosts/bubblesandbeyond-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bubblesandbeyond-hosts.yml
- group: other
  href: https://artifacts.apis.io/bubblesandbeyond/vendors/bubblesandbeyond-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bubblesandbeyond-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bubblesandbeyond/security/bubblesandbeyond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bubblesandbeyond-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bubblesandbeyondpetsalon.com
coverage:
  checked: '2026-10-06'
  detail: Bubblesandbeyond is a boutique pet care service with no public API offering.
  evidence:
  - status: 200
    url: https://www.bubblesandbeyondpetsalon.com
  reason: not-a-software-company
  state: none
created: '2026-10-06'
description: Bubblesandbeyond is a boutique pet care brand offering premium grooming, spa, and wellness services for dogs and cats. Founded to combine playful creativity with professional expertise, the company emphasizes personalized care, high-quality products, and a community-focused approach. While currently listed as a stub in the API Evangelist network, Bubblesandbeyond aims to develop a robust API ecosystem for appointment scheduling, client management, and service integration, reflecting its commitment to modern, tech-enabled pet care.
layout: provider
modified: '2026-10-06'
name: Bubblesandbeyond
nav: Providers
network: true
overview: Bubblesandbeyond is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pet Care, Grooming, Wellness, Appointment Scheduling, and API Development.
random_paper: 3
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.08
  coverage:
    artifact_dirs: 7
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
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/bubblesandbeyond/bubblesandbeyond-2026-11-03T122718.png
security:
- kind: domain-security
  name: Bubblesandbeyond Domain Security
  slug: bubblesandbeyond-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bubblesandbeyond
tags:
- Pet Care
- Grooming
- Wellness
- Appointment Scheduling
- API Development
website: https://www.bubblesandbeyondpetsalon.com
---
