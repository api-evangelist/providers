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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Scheduling logic as an API for transport and logistics (resource, route, duty and shift planning), offered as a ready-made Anexia Digital Engineering product. No public documentation, base URL or cont
  name: Anexia Scheduling API
  slug: anexia-scheduling-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/anexia-digital-engineering/hosts/anexia-digital-engineering-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anexia-digital-engineering-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://anexia.com/en/discover-anexia/press
- group: other
  title: ''
  type: Leadership
  url: https://anexia.com/en/discover-anexia/management
- group: auth
  href: https://artifacts.apis.io/anexia-digital-engineering/security/anexia-digital-engineering-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anexia-digital-engineering-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anexia.com/en/digital-engineering
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anexia
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anexia.com/en/legal/privacy-policy-2026
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anexia.com/en/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://anexia.com/en/digital-engineering/contact
coverage:
  checked: '2026-11-24'
  detail: The Anexia Scheduling API is advertised on the Digital Engineering products page with only a "Contact us" path; no docs, base URL or contract is public, and the Engine portal at engine.anexia-it.com redirects to a login.
  evidence:
  - status: 200
    url: https://anexia.com/en/digital-engineering/products/products-tools
  - status: 302
    url: https://engine.anexia-it.com/docs/
  - status: 404
    url: https://anexia.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-11-24'
description: Anexia Digital Engineering is the custom software and AI engineering business of the Anexia Group (Klagenfurt, Austria). It designs, builds and operates bespoke software on Anexia's own European cloud, and sells in-house products including the maas.maker demand-responsive transport platform, the Anexia Scheduling API for transport and logistics scheduling, and on-premise AI chatbots. The Scheduling API is marketed on the products page but has no public documentation or contract; access is via a sales conversation.
layout: provider
modified: '2026-11-24'
name: Anexia Digital Engineering
nav: Providers
network: true
overview: 'Anexia Digital Engineering is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software Development, Artificial Intelligence, Scheduling, and Mobility.


  Anexia Digital Engineering''s developer surface includes support and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.8
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Anexia Digital Engineering Domain Security
  slug: anexia-digital-engineering-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: anexia-digital-engineering
tags:
- Company
- Software Development
- Artificial Intelligence
- Scheduling
- Mobility
- Logistics
- Europe
website: https://anexia.com/en/digital-engineering
---
