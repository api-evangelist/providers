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
  href: https://artifacts.apis.io/lendsquare/security/lendsquare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lendsquare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lendsquare.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lendsquare
created: '2026-07-17'
description: Lendsquare was a community-lending / peer-to-peer lending startup surfaced as a portfolio company of 500 Global and added to the API Evangelist network as a stub for enrichment. The company is defunct. As of the 2026-07-19 enrichment pass lendsquare.com no longer hosts a product - the domain is parked on GoDaddy/Afternic nameservers (NS1.AFTERNIC.COM) and every path redirects to a "/lander" for-sale page, so there is no website, developer portal, documentation, or API surface to catalog. The only surviving first-party artifact is the dormant GitHub organization github.com/lendsquare, created 2013-07-09 and last updated 2015-04-24, holding two Ruby repositories that are third-party libraries the team consumed rather than APIs it published - "area" (place / area-code / zip conversion) and "dwolla-ruby" (Dwolla's official Ruby API wrapper), the latter indicating Lendsquare moved money via the Dwolla API. This profile is retained as a historical, defunct record; no API artifacts
  were generated because none exist to capture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lendsquare.png
layout: provider
modified: '2026-07-20'
name: Lendsquare
nav: Providers
network: true
overview: Lendsquare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Lending, Peer-to-Peer Lending, and Financial Services.
random_paper: 36
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lendsquare/lendsquare-2026-07-25T224908.png
security:
- kind: domain-security
  name: Lendsquare Domain Security
  slug: lendsquare-domain-security
  summary_line: TLSv1.3
slug: lendsquare
tags:
- Company
- Defunct
- Lending
- Peer-to-Peer Lending
- Financial Services
- Fintech
- Payments
website: https://lendsquare.com
---
