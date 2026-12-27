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
- description: API for Formula 1 data and services as described on the official site.
  name: Formula 1 API
  slug: formula-1-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/formula-1/well-known/formula-1-f1store-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/formula-1-f1store-security.txt
- group: agent
  href: https://artifacts.apis.io/formula-1/well-known/formula-1-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formula-1-well-known.yml
- group: other
  href: https://artifacts.apis.io/formula-1/hosts/formula-1-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formula-1-hosts.yml
- group: other
  href: https://artifacts.apis.io/formula-1/vendors/formula-1-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formula-1-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.formula1.com/en/information/legal-notices.7egvZU48hzrypubGBNcQKt
- group: auth
  href: https://artifacts.apis.io/formula-1/security/formula-1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formula-1-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.formula1.com
- group: commercial
  href: https://artifacts.apis.io/formula-1/terms/formula-1-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/formula-1-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/formula-1/eligibility/formula-1-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/formula-1-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/formula-1/data-license/formula-1-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/formula-1-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: Main site returns a JavaScript shell and no machine‑readable API documentation was found.
  evidence:
  - status: 200
    url: https://www.formula1.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Formula 1 (F1) is the premier international auto racing sport, governed by the FIA. It features a series of Grand Prix races across the globe, showcasing cutting‑edge automotive technology, elite drivers, and massive fan engagement. The sport’s official website provides news, race schedules, results, live timing, ticketing, merchandise, and a rich media experience for fans worldwide.
image: https://www.formula1.com/etc/designs/fom-website/social/f1-default-share.jpg
layout: provider
modified: '2026-10-13'
name: Formula 1
nav: Providers
network: true
overview: Formula 1 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Motorsports, Racing, and Entertainment.
random_paper: 12
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 11.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formula-1/formula-1-2026-11-03T132242.png
security:
- kind: domain-security
  name: Formula 1 Domain Security
  slug: formula-1-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: formula-1
tags:
- Company
- Sports
- Motorsports
- Racing
- Entertainment
- Media
website: https://www.formula1.com
---
