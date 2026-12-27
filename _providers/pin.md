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
  href: https://artifacts.apis.io/pin/security/pin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getpin.xyz/
- group: company
  title: ''
  type: Blog
  url: https://www.getpin.xyz/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.getpin.xyz/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getpin.xyz/privacy
- group: start
  title: ''
  type: Login
  url: https://app.getpin.xyz/login
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/getpinxyz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pinxyz
- group: other
  href: https://artifacts.apis.io/pin/privacy/pin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pin-privacy-policy.yml
created: '2026-07-17'
description: PIN (getpin.xyz) is a fintech platform that makes it easy to launch and operate an investment club or syndicate, handling the administrative, legal, and tax work for group startup investments so a community can pool capital and invest in VC-backed startups together. Members onboard in a few simple steps, commit to deals, vote, and PIN manages the tax filings and portfolio support for the lifecycle of the club. PIN is venture-backed by Initialized, NEA, Industry Ventures and others. As of this enrichment pass PIN publishes only a marketing site and a member web app (app.getpin.xyz); no public API, developer portal, OpenAPI/AsyncAPI specification, SDK, or /.well-known discovery surface was found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pin.png
layout: provider
modified: '2026-07-20'
name: PIN
nav: Providers
network: true
overview: 'PIN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investment, Investment Club, and Syndicate.


  PIN''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 16.6
      score: 6.3
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.36
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pin/pin-2026-09-02T151255.png
security:
- kind: domain-security
  name: PIN Domain Security
  slug: pin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pin
tags:
- Company
- Fintech
- Investment
- Investment Club
- Syndicate
- Venture Capital
- Startups
website: https://getpin.xyz/
---
