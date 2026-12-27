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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://micro-pep.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://micro-pep.com/media/
- group: other
  href: https://artifacts.apis.io/micropeptechnologies/hosts/micropeptechnologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/micropeptechnologies-hosts.yml
- group: auth
  href: https://artifacts.apis.io/micropeptechnologies/security/micropeptechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/micropeptechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.micro-pep.com
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host (https://api.micro-pep.com) despite probing common spec endpoints.
  evidence:
  - status: error
    url: https://api.micro-pep.com/openapi.json
  - status: error
    url: https://api.micro-pep.com/openapi.yaml
  - status: error
    url: https://api.micro-pep.com/swagger.json
  - status: error
    url: https://api.micro-pep.com/v1/openapi.json
  - status: error
    url: https://api.micro-pep.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Micropep develops natural micropeptide-based solutions that aim to protect crops and improve agricultural productivity. The company combines artificial intelligence, bioproduction, and delivery technologies to create affordable, sustainable products for farmers facing climate‑related challenges. Its focus is on delivering biological crop protection and stimulation tools derived from short proteins to support sustainable agriculture.
layout: provider
modified: '2026-12-16'
name: Micropeptechnologies
nav: Providers
network: true
overview: Micropeptechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Crop Protection, and AI‑Driven Discovery.
random_paper: 27
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 5.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.3
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Micropeptechnologies Domain Security
  slug: micropeptechnologies-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: micropeptechnologies
tags:
- Agriculture
- Crop Protection
- AI‑Driven Discovery
website: https://www.micro-pep.com
---
