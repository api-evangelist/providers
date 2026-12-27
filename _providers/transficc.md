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
- description: API for fixed income market connectivity and order routing.
  name: Transficc API
  slug: transficc-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://transficc.com/security
- group: auth
  href: https://artifacts.apis.io/transficc/well-known/transficc-staging-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transficc-staging-security.txt
- group: auth
  href: https://artifacts.apis.io/transficc/well-known/transficc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transficc-security.txt
- group: agent
  href: https://artifacts.apis.io/transficc/well-known/transficc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transficc-well-known.yml
- group: other
  href: https://artifacts.apis.io/transficc/hosts/transficc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transficc-hosts.yml
- group: other
  href: https://artifacts.apis.io/transficc/vendors/transficc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transficc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transficc.com/terms
- group: auth
  title: ''
  type: Security
  url: https://transficc.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transficc.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://transficc.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TransFICC
- group: auth
  href: https://artifacts.apis.io/transficc/security/transficc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/transficc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/transficc/security/transficc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transficc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transficc/security/transficc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transficc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transficc.com
created: '2026-12-23'
description: Transficc provides a SaaS platform for fixed income market connectivity, offering APIs for rates, credit, IRS, repo, and muni venues. Their One API enables order routing, market data, and post‑trade workflows across global venues. The service includes e‑trading automation, historical data services, and infrastructure hosting with low‑latency connectivity and disaster‑recovery. TransFICC targets financial institutions seeking to modernize fixed‑income trading, reduce latency, and simplify multi‑venue integration.
image: https://transficc.com/assets/uploads/images/_1200x630_crop_center-center_none/TransFICC-Logo-Master-Square-1a.jpeg
layout: provider
modified: '2026-12-23'
name: Transficc
nav: Providers
network: true
overview: Transficc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fixed Income, E Trading, Hosting, Infrastructure, and Market Data.
random_paper: 37
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    base: 14.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transficc Domain Security
  slug: transficc-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Transficc Vulnerability Disclosure
  slug: transficc-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Transficc Trust Center
  slug: transficc-trust-center
  summary_line: SOC 2, GDPR
slug: transficc
tags:
- Fixed Income
- E Trading
- Hosting
- Infrastructure
- Market Data
- Trading Automation
website: https://transficc.com
---
