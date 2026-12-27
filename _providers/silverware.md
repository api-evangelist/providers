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
- group: auth
  href: https://artifacts.apis.io/silverware/well-known/silverware-mypass2-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silverware-mypass2-security.txt
- group: auth
  href: https://artifacts.apis.io/silverware/well-known/silverware-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silverware-dashboard-security.txt
- group: agent
  href: https://artifacts.apis.io/silverware/well-known/silverware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/silverware-well-known.yml
- group: other
  href: https://artifacts.apis.io/silverware/hosts/silverware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/silverware-hosts.yml
- group: other
  href: https://artifacts.apis.io/silverware/vendors/silverware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/silverware-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.silverwarepos.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silverwarepos.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.silverwarepos.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.silverwarepos.com/newsroom/tag/Blog
- group: auth
  href: https://artifacts.apis.io/silverware/security/silverware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silverware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://silverwarepos.com/
- group: other
  href: https://artifacts.apis.io/silverware/privacy/silverware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silverware-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts found despite probing known hosts.
  evidence:
  - status: 200
    url: https://www.silverwarepos.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Silverware provides a comprehensive point‑of‑sale (POS) platform for the hospitality industry, offering solutions for restaurants, hotels, bars, and other food‑service venues. Their suite includes point‑of‑sale software, guest experience tools, online ordering, mobile technology, loyalty programs, and device‑as‑a‑service options, all designed to streamline operations and enhance customer engagement across multi‑unit enterprises.
image: http://static1.squarespace.com/static/68077a1da623b161a37467f0/t/68f255fef038f630de703133/1760712190529/SilverwareLogo2025.png?format=1500w
layout: provider
modified: '2026-10-28'
name: Silverware
nav: Providers
network: true
overview: 'Silverware is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Point-of-Sale, Restaurant, Hotels, and Software.


  Silverware''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 10.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silverware/silverware-2026-11-03T143215.png
security:
- kind: domain-security
  name: Silverware Domain Security
  slug: silverware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: silverware
tags:
- Hospitality
- Point-of-Sale
- Restaurant
- Hotels
- Software
website: https://silverwarepos.com/
---
