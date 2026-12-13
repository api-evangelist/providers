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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Eko provides an AI‑powered platform for product data consolidation; no public machine‑readable API specification was found.
  name: Eko API
  slug: eko-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/eko/hosts/eko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eko-hosts.yml
- group: auth
  href: https://artifacts.apis.io/eko/security/eko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eko-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: The provider's website and developer pages do not expose an OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract despite public documentation.
  evidence:
  - status: 404
    url: https://eko.com/openapi.json
  - status: 403
    url: https://playground.eko.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Eko provides an AI‑powered platform that consolidates product information—listings, images, videos, specifications, and marketing copy—into a single, continuously updated EkoFile. Retailers and consumer brands use it to ensure accurate product data across marketplaces, improve AI shopping assistant performance, and streamline campaign creation. The service offers tools for product capture, data validation, and automated listing checks, helping brands maintain consistent, high‑quality product representations worldwide.
layout: provider
modified: '2026-11-29'
name: Eko
nav: Providers
network: true
overview: Eko is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Artificial Intelligence, Product Data, Commerce, and Platform.
random_paper: 11
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.1
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eko Domain Security
  slug: eko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eko
tags:
- Retail
- Artificial Intelligence
- Product Data
- Commerce
- Platform
---
