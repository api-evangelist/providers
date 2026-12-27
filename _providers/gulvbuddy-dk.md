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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Gulvbuddy services, referenced in documentation.
  name: Gulvbuddy API
  slug: gulvbuddy-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gulvbuddy-dk/llms/gulvbuddy-dk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gulvbuddy-dk-llms.txt
- group: agent
  href: https://artifacts.apis.io/gulvbuddy-dk/well-known/gulvbuddy-dk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gulvbuddy-dk-well-known.yml
- group: other
  href: https://artifacts.apis.io/gulvbuddy-dk/hosts/gulvbuddy-dk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gulvbuddy-dk-hosts.yml
- group: other
  href: https://artifacts.apis.io/gulvbuddy-dk/vendors/gulvbuddy-dk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gulvbuddy-dk-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.gulvbuddy.dk/guides
- group: auth
  href: https://artifacts.apis.io/gulvbuddy-dk/security/gulvbuddy-dk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gulvbuddy-dk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gulvbuddy.dk/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite public documentation pages.
  evidence:
  - status: 200
    url: https://www.gulvbuddy.dk/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Gulvbuddy er en dansk virksomhed, der specialiserer sig i lægning af nye trægulve og slibning af eksisterende gulve. På deres hjemmeside kan man beregne et prisestimat online og få en fast pris efter et gratis tjek af dit gulv. De tilbyder både materialer og håndværk, med fokus på kvalitet og personlig service, og hjælper både private og erhverv med at forvandle deres gulve.
image: https://www.gulvbuddy.dk/opengraph-image
layout: provider
modified: '2026-11-10'
name: Gulvbuddy
nav: Providers
network: true
overview: 'Gulvbuddy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Flooring, Danish, Home Improvement, Construction, and Services.


  Gulvbuddy''s developer surface includes documentation and 6 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 8.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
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
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gulvbuddy-dk/gulvbuddy-dk-2026-12-08T213608.png
security:
- kind: domain-security
  name: Gulvbuddy Domain Security
  slug: gulvbuddy-dk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gulvbuddy-dk
tags:
- Flooring
- Danish
- Home Improvement
- Construction
- Services
- Company
website: https://gulvbuddy.dk/
---
