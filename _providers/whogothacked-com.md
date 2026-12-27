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
- description: Read‑only JSON API providing breach records without authentication. Documentation at https://whogothacked.com/developers.
  name: Who Got Hacked API
  slug: who-got-hacked-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/whogothacked-com/llms/whogothacked-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whogothacked-com-llms.txt
- group: other
  href: https://artifacts.apis.io/whogothacked-com/hosts/whogothacked-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whogothacked-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/whogothacked-com/vendors/whogothacked-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whogothacked-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whogothacked
- group: auth
  href: https://artifacts.apis.io/whogothacked-com/security/whogothacked-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whogothacked-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whogothacked.com
- group: docs
  title: ''
  type: Documentation
  url: https://whogothacked.com/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whogothacked.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whogothacked.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whogothacked.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whogothacked.com/terms
coverage:
  checked: '2026-11-22'
  detail: Developer portal pages are rendered with JavaScript and no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://whogothacked.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Who Got Hacked provides a free daily alert service that tracks data breach incidents across organizations. Users can subscribe with an email to receive summaries of new breach records, each linking to source filings and disclosures. The platform aggregates information from public breach registries, SEC filings, and health privacy portals to keep stakeholders informed.
image: https://whogothacked.com/opengraph-image?91aa691e27c02722
layout: provider
modified: '2026-11-21'
name: Who Got Hacked
nav: Providers
network: true
overview: 'Who Got Hacked is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Breaches, Alerts, and MCP.


  Who Got Hacked''s developer surface includes documentation and 10 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Who Got Hacked Domain Security
  slug: whogothacked-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whogothacked-com
tags:
- Data Breaches
- Alerts
- MCP
website: https://whogothacked.com
---
