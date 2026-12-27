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
- description: Developer portal for Kontakt offering API documentation.
  name: Kontakt API
  slug: kontakt-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kontakt/llms/kontakt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kontakt-llms.txt
- group: auth
  href: https://artifacts.apis.io/kontakt/well-known/kontakt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kontakt-security.txt
- group: agent
  href: https://artifacts.apis.io/kontakt/well-known/kontakt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kontakt-well-known.yml
- group: other
  href: https://artifacts.apis.io/kontakt/hosts/kontakt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kontakt-hosts.yml
- group: other
  href: https://artifacts.apis.io/kontakt/vendors/kontakt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kontakt-vendors.yml
- group: build
  href: https://artifacts.apis.io/kontakt/packages/kontakt-packages.yml
  title: ''
  type: SDKs
  url: packages/kontakt-packages.yml
- group: build
  href: https://artifacts.apis.io/kontakt/packages/kontakt-packages.yml
  title: ''
  type: Packages
  url: packages/kontakt-packages.yml
- group: auth
  href: https://artifacts.apis.io/kontakt/security/kontakt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kontakt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kontakt.io/
coverage:
  checked: '2026-12-05'
  detail: Developer portal pages are rendered via JavaScript and return 403 for direct OpenAPI spec URLs.
  evidence:
  - status: 403
    url: https://kontakt.io/openapi.yaml
  - status: 200
    url: https://developer.kontakt.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: 'Kontakt is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-05'
name: Kontakt
nav: Providers
network: true
overview: Kontakt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 4
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 8.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/kontakt/kontakt-2026-12-08T223322.png
security:
- kind: domain-security
  name: Kontakt Domain Security
  slug: kontakt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kontakt
tags:
- Company
website: https://kontakt.io/
---
