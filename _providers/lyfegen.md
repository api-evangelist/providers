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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Anios API provides ... (placeholder)
  name: Anios API
  slug: anios-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lyfegen/llms/lyfegen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyfegen-llms.txt
- group: auth
  href: https://artifacts.apis.io/lyfegen/well-known/lyfegen-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lyfegen-app-security.txt
- group: agent
  href: https://artifacts.apis.io/lyfegen/well-known/lyfegen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lyfegen-well-known.yml
- group: other
  href: https://artifacts.apis.io/lyfegen/hosts/lyfegen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lyfegen-hosts.yml
- group: other
  href: https://artifacts.apis.io/lyfegen/vendors/lyfegen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lyfegen-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lyfegen.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.lyfegen.com/
- group: auth
  href: https://artifacts.apis.io/lyfegen/security/lyfegen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyfegen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lyfegen.com/
created: '2026-12-06'
description: Lyfegen provides healthcare technology solutions that improve revenue cycle efficiency, data analytics, and patient access. Their platform integrates with existing health systems to streamline billing, reduce claim denials, and enhance financial performance for providers.
image: https://cdn.prod.website-files.com/65bd1ec96830ba943a7adf41/65ee1b239429fdb35fbb366c_home.webp
layout: provider
modified: '2026-12-06'
name: Lyfegen
nav: Providers
network: true
overview: 'Lyfegen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Software-as-a-Service, Revenue Cycle, and Data Analytics.


  Lyfegen''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lyfegen/lyfegen-2026-12-08T225618.png
security:
- kind: domain-security
  name: Lyfegen Domain Security
  slug: lyfegen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lyfegen
tags:
- Healthcare
- Software-as-a-Service
- Revenue Cycle
- Data Analytics
website: https://www.lyfegen.com/
---
