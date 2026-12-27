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
    agent_skills: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Guestline API portal listing of available APIs.
  name: Guestline API
  slug: guestline-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/guestline/well-known/guestline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guestline-well-known.yml
- group: agent
  href: https://artifacts.apis.io/guestline/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/guestline/llms/guestline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guestline-llms.txt
- group: other
  href: https://artifacts.apis.io/guestline/hosts/guestline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guestline-hosts.yml
- group: other
  href: https://artifacts.apis.io/guestline/vendors/guestline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guestline-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.theaccessgroup.com/en-gb/about/news/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.guestline.com/
- group: auth
  href: https://artifacts.apis.io/guestline/security/guestline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guestline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guestline.com/
coverage:
  checked: '2026-10-12'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developers.guestline.com/apis
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-12'
description: Guestline provides hospitality management software solutions as part of The Access Group. Their platform helps hotels, resorts, and other accommodation providers manage bookings, front‑desk operations, housekeeping, revenue, and guest experiences. Integrated with a suite of finance, HR, and property maintenance tools, Guestline enables property owners to streamline operations, improve efficiency, and deliver better service across multiple locations.
image: https://www.theaccessgroup.com/media/emqaqtdb/accessgroup.png?width=1200&height=630&v=1db4fc939acac40
layout: provider
modified: '2026-10-12'
name: Guestline
nav: Providers
network: true
overview: 'Guestline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Software, Software-as-a-Service, and Travel.


  Guestline''s developer surface includes documentation and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 15.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guestline/guestline-2026-11-03T133121.png
security:
- kind: domain-security
  name: Guestline Domain Security
  slug: guestline-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: guestline
tags:
- Company
- Hospitality
- Software
- Software-as-a-Service
- Travel
website: https://guestline.com/
---
