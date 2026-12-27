---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Requires approval
  onboarding: approval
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
- description: The partner-facing hotel search API operated by Super.com under its original SnapTravel brand. The host is live and self-identifies ("Welcome to the Partner Search API for SnapTravel"), but the API is
  name: SnapTravel Partner Search API
  slug: snaptravel-partner-search-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/supercom/security/supercom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supercom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/supercom/security/supercom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supercom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.super.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/snaptravel
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.super.com/help
- group: auth
  href: https://artifacts.apis.io/supercom/well-known/supercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supercom-security.txt
- group: agent
  href: https://artifacts.apis.io/supercom/well-known/supercom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supercom-well-known.yml
- group: agent
  href: https://artifacts.apis.io/supercom/llms/supercom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supercom-llms.txt
- group: auth
  href: https://artifacts.apis.io/supercom/security/supercom-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/supercom-vulnerability-disclosure.yml
coverage:
  checked: '2026-08-05'
  detail: api.snaptravel.com answers 200 with the plain-text line "Welcome to the Partner Search API for SnapTravel" but every documentation path on it 404s, no developer/docs/partner subdomain resolves for super.com, and the hotel search API is only obtainable through a business partnership — so there is no public reference or machine-readable spec to harvest.
  evidence:
  - status: 200
    url: https://api.snaptravel.com/
  - status: 404
    url: https://api.snaptravel.com/openapi.json
  - status: 404
    url: https://api.snaptravel.com/api-docs
  - status: 403
    url: https://www.super.com/
  reason: sales-gate
  state: gated
created: '2026-08-05'
description: 'Super.com (formerly SnapTravel and Snapcommerce) is a consumer savings company founded in 2016 by Hussein Fazal and Henry Shi, headquartered in San Francisco with engineering roots in Toronto. Its app bundles SuperTravel hotel booking, flights, SuperShop savings, SuperCash cash back and credit building, SuperPay, and SuperRx prescription discounts, and the company reports more than $2 billion in sales processed since launch on roughly $150 million raised across seed through Series C. Its only developer-facing surface is the SnapTravel Partner Search API at api.snaptravel.com — a hotel search-and-book integration offered to business partners. No public API reference, developer portal, or machine-readable specification is published: every documentation path on the API host returns 404, no developer/docs subdomain resolves, and the www.super.com HTML surface is served behind a Cloudflare bot challenge. The company does publish an RFC 9116 security.txt naming a security contact
  and an invite-only Bugcrowd program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supercom.png
layout: provider
modified: '2026-08-05'
name: Super.com
nav: Providers
network: true
overview: Super.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hotels, Booking, and Flights.
random_paper: 38
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 9.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supercom/supercom-2026-09-02T161225.png
security:
- kind: domain-security
  name: Super.com Domain Security
  slug: supercom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Super.com Vulnerability Disclosure
  slug: supercom-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: supercom
tags:
- Company
- Travel
- Hotels
- Booking
- Flights
- Consumer Finance
- Cashback
- Savings
- Prescription Discounts
- Mobile App
website: https://www.super.com/
---
