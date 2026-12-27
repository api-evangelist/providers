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
- group: operate
  href: https://artifacts.apis.io/bitcoin-de/changelog/bitcoin-de-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bitcoin-de-changelog.yml
- group: other
  href: https://artifacts.apis.io/bitcoin-de/hosts/bitcoin-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitcoin-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitcoin-de/vendors/bitcoin-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitcoin-de-vendors.yml
- group: build
  href: https://artifacts.apis.io/bitcoin-de/packages/bitcoin-de-packages.yml
  title: ''
  type: SDKs
  url: packages/bitcoin-de-packages.yml
- group: build
  href: https://artifacts.apis.io/bitcoin-de/packages/bitcoin-de-packages.yml
  title: ''
  type: Packages
  url: packages/bitcoin-de-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.bitcoin.de/de/login
- group: auth
  href: https://artifacts.apis.io/bitcoin-de/security/bitcoin-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitcoin-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitcoin.de/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bitcoin.de/de/api/tapi/doc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitcoin.de/de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitcoin.de/de/datenschutzerklaerung
- group: commercial
  title: ''
  type: Legal
  url: https://www.bitcoin.de/de/impressum
- group: operate
  title: ''
  type: Support
  url: https://www.bitcoin.de/de/kontakt
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.bitcoin.de/de/faq
- group: company
  title: ''
  type: Blog
  url: https://www.bitcoin.de/de/presse
- group: auth
  title: ''
  type: Security
  url: https://www.bitcoin.de/de/bug-bounty
- group: commercial
  href: https://artifacts.apis.io/bitcoin-de/terms/bitcoin-de-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitcoin-de-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitcoin-de/privacy/bitcoin-de-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitcoin-de-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitcoin-de/eligibility/bitcoin-de-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitcoin-de-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitcoin-de/ai-preferences/bitcoin-de-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitcoin-de-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bitcoin-de/data-license/bitcoin-de-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitcoin-de-data-license.yml
created: '2026-10-27'
description: Bitcoin.de is a German cryptocurrency exchange and marketplace offering buying, selling, and trading of Bitcoin and other digital assets. It provides a platform for users to manage crypto portfolios, access price data, and utilize P2P trading services. The company operates under regulatory oversight in Germany and aims to make cryptocurrency accessible to a broad audience.
layout: provider
modified: '2026-10-27'
name: Bitcoin.de
nav: Providers
network: true
overview: 'Bitcoin.de is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Bitcoin.de''s developer surface includes changelog, documentation, legal docs, support, engineering blog, and 16 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 19.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 35.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitcoin-de/bitcoin-de-2026-11-03T121755.png
security:
- kind: domain-security
  name: Bitcoin.de Domain Security
  slug: bitcoin-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitcoin-de
tags:
- Company
website: https://www.bitcoin.de/
---
