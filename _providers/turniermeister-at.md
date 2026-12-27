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
  href: https://artifacts.apis.io/turniermeister-at/llms/turniermeister-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turniermeister-at-llms.txt
- group: other
  href: https://artifacts.apis.io/turniermeister-at/hosts/turniermeister-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turniermeister-at-hosts.yml
- group: auth
  href: https://artifacts.apis.io/turniermeister-at/security/turniermeister-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turniermeister-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turniermeister.at/
- group: docs
  title: ''
  type: Documentation
  url: https://turniermeister.at/de/
- group: commercial
  title: ''
  type: Pricing
  url: https://turniermeister.at/de/preise/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turniermeister.at/de/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://turniermeister.at/de/
- group: operate
  title: ''
  type: Support
  url: https://turniermeister.at/de/kontakt/
coverage:
  checked: '2026-11-27'
  detail: The provider's website and documentation are plain HTML with no publicly available OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://turniermeister.at/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Turniermeister provides an online tournament management platform for clubs, associations and event organizers. It offers tools to plan seasons, create tournament formats, generate schedules, track live results, and share results via QR codes. The service supports various sports such as football, volleyball, table tennis, darts and more, with both free and paid plans, and stores data on German servers with encryption.
image: https://turniermeister.at/og-image.png
layout: provider
modified: '2026-11-27'
name: Turniermeister
nav: Providers
network: true
overview: 'Turniermeister is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tournament, Sports, Management, Software-as-a-Service, and German.


  Turniermeister''s developer surface includes documentation, pricing, support, and 6 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Turniermeister Domain Security
  slug: turniermeister-at-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turniermeister-at
tags:
- Tournament
- Sports
- Management
- Software-as-a-Service
- German
website: https://turniermeister.at/
---
