---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rasa-world/llms/rasa-world-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rasa-world-llms.txt
- group: other
  href: https://artifacts.apis.io/rasa-world/hosts/rasa-world-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rasa-world-hosts.yml
- group: other
  href: https://artifacts.apis.io/rasa-world/vendors/rasa-world-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rasa-world-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rasa-world/security/rasa-world-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rasa-world-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rasaworld.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rasaworld.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rasaworld.com/terms#privacy
- group: company
  title: ''
  type: Blog
  url: https://rasaworld.com/blog
- group: operate
  title: ''
  type: Support
  url: https://rasaworld.com/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rasaworld.com/terms
coverage:
  checked: '2026-12-23'
  detail: RASA World is an event agency whose only software, the Tabulah guest-management platform, is marketed as exclusive to RASA clients with no API, SDK or developer docs on rasaworld.com or tabulah.com, and no contract was found at rasaworld.com/openapi.json or api.rasaworld.com.
  evidence:
  - status: 200
    url: https://rasaworld.com/tabulah
  - status: 404
    url: https://rasaworld.com/openapi.json
  - status: 200
    url: https://www.tabulah.com/
  - status: 200
    url: https://rasaworld.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: RASA World (RASA World Group, Inc.) is a Los Angeles-based live brand experience and event company. Its ecosystem spans Atelier by RASA, an experiential marketing and creative production agency producing festivals, brand activations, fashion-week shows and after-parties for brands such as Google, Delta, Rivian and Aston Martin; original event IPs such as Pier Play, Thrill City and MONUMENTS; and Tabulah by RASA (tabulah.com), an event technology platform unifying ticketing, guest management, CRM, loyalty and post-event analytics that is offered exclusively to RASA clients. No public API, SDK or developer program is published.
image: https://rasaworld.com/og-image.jpg
layout: provider
modified: '2026-12-23'
name: RASA World
nav: Providers
network: true
overview: 'RASA World is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Experiential Marketing, Event-Production, and Event Technology.


  RASA World''s developer surface includes engineering blog, support, and 8 more developer resources.'
plans:
- name: RASA World Plans Pricing
  plan_count: 0
  slug: rasa-world-plans-pricing
random_paper: 20
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RASA World Domain Security
  slug: rasa-world-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rasa-world
tags:
- Company
- Event
- Experiential Marketing
- Event-Production
- Event Technology
- Ticketing
- Guest Management
website: https://rasaworld.com
---
