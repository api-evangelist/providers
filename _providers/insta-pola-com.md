---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
- description: Public API documentation for Insta-Pola photo gallery platform. Provides endpoints for managing galleries, uploading photos, and retrieving live photo streams.
  name: Insta-Pola API
  slug: insta-pola-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/insta-pola-com/plans/insta-pola-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insta-pola-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/insta-pola-com/llms/insta-pola-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insta-pola-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/insta-pola-com/well-known/insta-pola-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insta-pola-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/insta-pola-com/hosts/insta-pola-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insta-pola-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/insta-pola-com/vendors/insta-pola-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insta-pola-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.insta-pola.com/guides
- group: auth
  href: https://artifacts.apis.io/insta-pola-com/security/insta-pola-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insta-pola-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.insta-pola.com/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://www.insta-pola.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Insta‑Pola provides a shared photo gallery and live wall solution for events such as weddings, parties, and seminars. Guests can upload photos instantly via a QR code without needing an app. The platform offers a free 48‑hour trial, customizable layouts, and real‑time photo streams, making event photography seamless and collaborative.
image: https://www.insta-pola.com/img/og-home.jpg?v=3
layout: provider
modified: '2026-11-12'
name: Insta‑Pola
nav: Providers
network: true
overview: 'Insta‑Pola is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Photos, Event, Gallery, Collaboration, and Software-as-a-Service.


  Insta‑Pola''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: Insta‑Pola Plans Pricing
  plan_count: 1
  slug: insta-pola-com-plans-pricing
random_paper: 20
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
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
screenshot: https://apis.io/screenshots/insta-pola-com/insta-pola-com-2026-12-08T220759.png
security:
- kind: domain-security
  name: Insta‑Pola Domain Security
  slug: insta-pola-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: insta-pola-com
tags:
- Photos
- Event
- Gallery
- Collaboration
- Software-as-a-Service
website: https://www.insta-pola.com/
---
