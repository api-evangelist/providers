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
- group: company
  title: ''
  type: About
  url: https://aero.com/our-story
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.aero.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goaero
- group: company
  title: ''
  type: Careers
  url: https://aero.com/joinaero
- group: other
  title: ''
  type: x-secondary-market-listing
  url: https://equityzen.com/company/aero11d2
- group: agent
  href: https://artifacts.apis.io/aero/llms/aero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aero-llms.txt
- group: other
  title: ''
  type: x-gds-distribution
  url: https://aero.com/travel-advisors
- group: auth
  href: https://artifacts.apis.io/aero/security/aero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aero.com/
- group: operate
  title: ''
  type: Support
  url: https://aero.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aero.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aero.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/aero/terms/aero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aero/privacy/aero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aero/eligibility/aero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aero-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aero/data-license/aero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aero-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Aero is a consumer semi-private airline whose only machine-readable distribution channel is Sabre GDS under airline designator 5E / plating carrier 307 — a third-party channel, not an API it publishes; aero.com is a Next.js SPA that answers 200 with the homepage for every unknown path (including /openapi.json and every /.well-known/* probe), robots.txt disallows its internal /api/* routes, and api./developer./docs.aero.com are wildcard DNS with no valid certificate.
  evidence:
  - status: 200
    url: https://aero.com/openapi.json
  - status: 200
    url: https://aero.com/thisdoesnotexist-control-12345
  - status: 200
    url: https://aero.com/.well-known/agent-card.json
  - status: 200
    url: https://aero.com/robots.txt
  - status: 200
    url: https://aero.com/gds-ticketing-guide
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: 'Aero Technologies, Inc. is a Van Nuys, California semi-private airline founded in 2019 by Uber co-founder Garrett Camp, selling individual seats on scheduled flights and on-demand charters operated exclusively from private terminals. Its fleet comprises Embraer ERJ135 and Legacy 600 jets plus Gulfstream IV-SP aircraft, flying Los Angeles to New York City, Aspen, Sun Valley, Napa Valley, Los Cabos, Las Vegas, Maui, Miami, Heber and Greater Palm Springs. Aero distributes through aero.com, its mobile app, a travel-advisor channel, and Sabre GDS under airline designator 5E with plating carrier 307. It is a consumer travel brand: no public developer API, developer portal, SDK, webhook surface or machine-readable specification is published.'
image: https://aero.com/_next/static/images/social-e232bb93c09bb5dc467b8481214a3c30.jpg
layout: provider
modified: '2026-08-06'
name: Aero
nav: Providers
network: true
overview: 'Aero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Air Travel, Airlines, and Private Aviation.


  Aero''s developer surface includes support and 15 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.73
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aero/aero-2026-08-07T161005.png
security:
- kind: domain-security
  name: Aero Domain Security
  slug: aero-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aero
tags:
- Company
- Travel
- Air Travel
- Airlines
- Private Aviation
- Transportation
- Booking
- Consumer
- Aviation
website: https://aero.com/
---
