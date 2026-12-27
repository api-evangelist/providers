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
api_count: 1
apis:
- description: Access control and pass management API
  name: Entrino API
  slug: entrino-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/entrino/hosts/entrino-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entrino-hosts.yml
- group: other
  href: https://artifacts.apis.io/entrino/vendors/entrino-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entrino-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.entrino.net/privacy-policy
- group: auth
  href: https://artifacts.apis.io/entrino/security/entrino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entrino-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entrino.net/
- group: other
  href: https://artifacts.apis.io/entrino/privacy/entrino-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/entrino-privacy-policy.yml
coverage:
  checked: '2026-10-16'
  detail: Entrino's homepage requires region selection and renders content via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.entrino.net/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-16'
description: Entrino.net provides access control and pass management solutions for venues and events. Their platform enables organizers to manage visitor entry, issue digital passes, and enforce security policies in real time. With multi‑regional support, Entrino offers customizable access rules, analytics, and integration options for ticketing systems, ensuring smooth and secure experiences for both staff and attendees.
layout: provider
modified: '2026-10-16'
name: Entrino.net
nav: Providers
network: true
overview: Entrino.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Access Control, Event Management, Security, Software-as-a-Service, and Entrino.
random_paper: 7
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/entrino/entrino-2026-11-03T131540.png
security:
- kind: domain-security
  name: Entrino.net Domain Security
  slug: entrino-domain-security
  summary_line: TLSv1.3
slug: entrino
tags:
- Access Control
- Event Management
- Security
- Software-as-a-Service
- Entrino
website: https://entrino.net/
---
