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
  href: https://artifacts.apis.io/preipo/hosts/preipo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/preipo-hosts.yml
- group: auth
  href: https://artifacts.apis.io/preipo/security/preipo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preipo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://preipo.com
coverage:
  checked: '2026-12-24'
  detail: preipo.com is PreIPO Corporation's own domain (named in its PR Newswire release) but its HTTP port only redirects to HTTPS, which fails the TLS handshake (tlsv1 alert internal error) for both apex and www hosts; the last Wayback snapshot is 2024-10-07, and the company is reported as having ceased operations. No API surface, docs or other link-property pages could be read.
  evidence:
  - status: 200
    url: https://www.prnewswire.com/news-releases/preipo-corp-licenses-platform-for-international-primary-and-secondary-offerings-of-private-securities-301486585.html
  - status: 301
    url: http://preipo.com
  - status: TLS handshake failure (no HTTP status)
    url: https://preipo.com
  - status: TLS handshake failure (no HTTP status)
    url: https://www.preipo.com
  - status: 200
    url: https://archive.org/wayback/available?url=preipo.com
  - status: 403
    url: https://equityzen.com/company/preipo/
  reason: site-unreachable
  state: none
created: '2026-12-19'
description: PreIPO (PreIPO Corporation, Boca Raton, Florida) was a financial technology provider specialized in private market securities transactions for investors, issuers and broker dealers. It ran a responsive web platform at preipo.com for primary and secondary offerings of private securities, licensed to broker-dealers and offered directly to investors and issuers, alongside PreIPO-as-a-Service, Diligence-as-a-Service and the PreIPO Intelli research program. Secondary market sources report that the company has ceased operations, and preipo.com no longer completes an HTTPS handshake. No public API, developer portal or documentation has been found.
layout: provider
modified: '2026-12-24'
name: PreIPO
nav: Providers
network: true
overview: PreIPO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Private Markets, Pre-IPO, and Secondary Market.
random_paper: 15
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.7
      facet: regulatory
      mean: 20.6
      score: 2.6
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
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
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PreIPO Domain Security
  slug: preipo-domain-security
  summary_line: DMARC
slug: preipo
tags:
- Company
- Fintech
- Private Markets
- Pre-IPO
- Secondary Market
- Broker Dealers
- Investing
website: https://preipo.com
---
