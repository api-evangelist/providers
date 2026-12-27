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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TPG Hotels, Resorts & Marinas
  name: ionic-digital
  slug: ionic-digital
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ionic-digital/llms/ionic-digital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ionic-digital-llms.txt
- group: other
  href: https://artifacts.apis.io/ionic-digital/hosts/ionic-digital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ionic-digital-hosts.yml
- group: other
  href: https://artifacts.apis.io/ionic-digital/vendors/ionic-digital-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ionic-digital-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tpghotelsandresorts.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/ionic-digital/security/ionic-digital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ionic-digital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tpghotelsandresorts.com/
created: '2026-12-04'
description: Ionic Digital is a hospitality management brand operating under TPG Hotels, Resorts & Marinas. It provides sophisticated hotel owner‑operator services, including operations leadership, business development, community engagement, and full‑service branding for boutique and independent hotels, as well as food‑beverage and marina management. The brand leverages decades of experience to deliver performance, value creation, and comprehensive support across the hospitality sector.
image: https://symphony.cdn.tambourine.com/tpg-hotels-resorts-marinas/media/tpg-portfolio-brandedfullservice-intro-64075a07b6a68.jpg
layout: provider
modified: '2026-12-04'
name: Ionic Digital
nav: Providers
network: true
overview: Ionic Digital is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotel Management, Services, and TPG Group.
random_paper: 29
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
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
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ionic Digital Domain Security
  slug: ionic-digital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ionic-digital
tags:
- Company
- Hospitality
- Hotel Management
- Services
- TPG Group
website: https://www.tpghotelsandresorts.com/
---
