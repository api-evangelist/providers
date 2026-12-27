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
  href: https://artifacts.apis.io/amenli/hosts/amenli-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amenli-hosts.yml
- group: other
  href: https://artifacts.apis.io/amenli/vendors/amenli-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amenli-vendors.yml
- group: auth
  href: https://artifacts.apis.io/amenli/security/amenli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amenli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amenli.com/
- group: company
  title: ''
  type: Blog
  url: https://www.blog.amenli.com/
- group: operate
  title: ''
  type: Support
  url: https://www.amenli.com/contact
- group: start
  title: ''
  type: Login
  url: https://portal.amenli.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amenli.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amenli.com/ourPrivacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amenli/
created: '2026-12-09'
description: Amenli is an online insurance broker based in Cairo, Egypt, licensed by Egypt's Financial Regulatory Authority (FRA). Through its website, quote engine and mobile apps it lets individuals and businesses compare and buy motor, home, business medical and business insurance from Egyptian insurers, with a dedicated insurance advisor and claims support. A Y Combinator-backed company; no public developer API is advertised on its site.
image: https://www.amenli.com/icon.svg
layout: provider
modified: '2026-12-09'
name: Amenli
nav: Providers
network: true
overview: 'Amenli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Insurance Broker, and Egypt.


  Amenli''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 16.6
      score: 7.9
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Amenli Domain Security
  slug: amenli-domain-security
  summary_line: TLSv1.3 · DMARC
slug: amenli
tags:
- Company
- Insurance
- Insurtech
- Insurance Broker
- Egypt
- Fintech
website: https://www.amenli.com/
---
