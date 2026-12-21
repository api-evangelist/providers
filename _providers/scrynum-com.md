---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/scrynum-com/security/scrynum-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scrynum-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scrynum-com/security/scrynum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrynum-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrynum.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scrynum.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://scrynum.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://scrynum.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://scrynum.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrynum.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrynum.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://scrynum.com/signup-free
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scrynum.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://scrynum.com/changelog
created: '2026-12-17'
description: 'Scrynum is a bulk domain-intelligence service: a searchable infrastructure database of the web with DNS, HTTP, TLS certificate, GeoIP, CMS-detection, web-server and hosting fields per domain. It offers a REST JSON API (domain lookup, batch lookup, filtered search, stats, aggregations such as CMS adoption, export jobs) authenticated with an X-API-Key, an open unauthenticated CMS aggregate sample, and downloadable CSV/JSONL datasets.'
layout: provider
modified: '2026-12-17'
name: Scrynum
nav: Providers
network: true
overview: 'Scrynum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Domains, Web Intelligence, CMS Detection, and TLS Certificates.


  Scrynum''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, changelog, and 6 more developer resources.'
plans:
- name: Scrynum Plans Pricing
  plan_count: 5
  slug: scrynum-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Scrynum Rate Limits
  slug: scrynum-com-rate-limits
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 31.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 49.0
    catalog_earned_first_party: 24.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 44.6
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scrynum Domain Security
  slug: scrynum-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Scrynum Vulnerability Disclosure
  slug: scrynum-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: scrynum-com
tags:
- Company
- Domains
- Web Intelligence
- CMS Detection
- TLS Certificates
- DNS
- Datasets
website: https://scrynum.com/
---
