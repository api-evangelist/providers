---
access_model:
  confidence: low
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/onetwotrip/hosts/onetwotrip-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onetwotrip-hosts.yml
- group: build
  href: https://artifacts.apis.io/onetwotrip/integrations/onetwotrip-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onetwotrip-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.onetwotrip.com/en-gb/
- group: auth
  href: https://artifacts.apis.io/onetwotrip/security/onetwotrip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onetwotrip-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://support.onetwotrip.com/hc/en-gb
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.onetwotrip.com/hc/en-gb/sections/201758669
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.onetwotrip.com/hc/en-gb/articles/208009765-OneTwoTrip-Privacy-Policy
- group: company
  title: ''
  type: Blog
  url: https://www.onetwotrip.com/ru/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onetwotrip
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://support.onetwotrip.com/hc/en-gb/articles/208009765-OneTwoTrip-Privacy-Policy
coverage:
  checked: '2026-12-23'
  detail: OneTwoTrip runs a consumer travel site, a B2B travel service and a white-label partner programme sold through an application form at partner.onetwotrip.com, but publishes no developer portal, API documentation or machine-readable contract on any of its hosts.
  evidence:
  - status: 200
    url: https://www.onetwotrip.com/en-gb/
  - status: 200
    url: https://partner.onetwotrip.com/
  - status: 200
    url: https://b2b.onetwotrip.com/
  - status: 404
    url: https://www.onetwotrip.com/ru/partners/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: OneTwoTrip is an online travel agency serving Russia and the CIS that sells flights, hotels, rail, bus tickets and car rentals through its website and mobile apps, and runs OneTwoTrip for Business (b2b.onetwotrip.com) for corporate travel and a partner programme (partner.onetwotrip.com) that builds white-label travel platforms for banks, retailers and loyalty programmes. It was backed by Atomico. No public developer API, API documentation or machine-readable contract is published; partner integrations are arranged through an application form.
image: https://www.onetwotrip.com/apple-touch-icon.png
layout: provider
modified: '2026-12-23'
name: OneTwoTrip
nav: Providers
network: true
overview: 'OneTwoTrip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Online Travel Agency, Flights, and Hotels.


  OneTwoTrip''s developer surface includes support, engineering blog, and 8 more developer resources.'
plans:
- name: OneTwoTrip Plans Pricing
  plan_count: 0
  slug: onetwotrip-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: OneTwoTrip Rate Limits
  slug: onetwotrip-rate-limits
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneTwoTrip Domain Security
  slug: onetwotrip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onetwotrip
tags:
- Company
- Travel
- Online Travel Agency
- Flights
- Hotels
- Rail
- Corporate Travel
- White Label
website: https://www.onetwotrip.com/en-gb/
---
