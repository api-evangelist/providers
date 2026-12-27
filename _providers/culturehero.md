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
- description: Culturehero API
  name: Culturehero API
  slug: culturehero-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/culturehero/llms/culturehero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/culturehero-llms.txt
- group: other
  href: https://artifacts.apis.io/culturehero/hosts/culturehero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/culturehero-hosts.yml
- group: other
  href: https://artifacts.apis.io/culturehero/vendors/culturehero-vendors.yml
  title: ''
  type: Vendors
  url: vendors/culturehero-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.culturehero.co/team
- group: auth
  href: https://artifacts.apis.io/culturehero/security/culturehero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/culturehero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.culturehero.co
coverage:
  checked: '2026-10-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the API host.
  evidence:
  - status: 0
    url: https://api.culturehero.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Transform workplace culture with Culture Hero's expert solutions. We specialise in workplace culture improvement, team collaboration, employee engagement strategies, and leadership development. Our tailored workshops, executive coaching, and research-backed programs drive productivity, employee retention, and organizational success.
image: https://static.wixstatic.com/media/db8e88_c26f5ceb29754e08870133cdca36a810%7Emv2.png/v1/fit/w_2500,h_1330,al_c/db8e88_c26f5ceb29754e08870133cdca36a810%7Emv2.png
layout: provider
modified: '2026-10-12'
name: Culturehero
nav: Providers
network: true
overview: Culturehero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Employee Engagement, Mental Health, Leadership Development, Workshops, and Consulting.
random_paper: 2
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/culturehero/culturehero-2026-11-03T125758.png
security:
- kind: domain-security
  name: Culturehero Domain Security
  slug: culturehero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: culturehero
tags:
- Employee Engagement
- Mental Health
- Leadership Development
- Workshops
- Consulting
- Culture Programs
website: https://www.culturehero.co
---
