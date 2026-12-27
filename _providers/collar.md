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
- group: other
  href: https://artifacts.apis.io/collar/hosts/collar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collar-hosts.yml
- group: other
  href: https://artifacts.apis.io/collar/vendors/collar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collar-vendors.yml
- group: auth
  href: https://artifacts.apis.io/collar/security/collar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usecollarai.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.usecollarai.com/about.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usecollarai.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usecollarai.com/terms.html
created: '2026-12-14'
description: Collar provides AI-powered tools for investor relations teams, helping automate scheduling, earnings call Q&A preparation, follow‑up drafting, and market intelligence aggregation. Backed by Y Combinator, the platform integrates across calendars, documents, and communication channels to streamline IR workflows, improve investor targeting, and ensure consistent messaging across conferences, roadshows, and earnings events. The service aims to reduce manual effort and increase the quality of investor communications.
layout: provider
modified: '2026-12-14'
name: Collar
nav: Providers
network: true
overview: 'Collar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Investor Relations, Automation, and Software-as-a-Service.


  Collar''s developer surface includes documentation and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Collar Domain Security
  slug: collar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: collar
tags:
- Company
- Artificial Intelligence
- Investor Relations
- Automation
- Software-as-a-Service
website: https://usecollarai.com
---
