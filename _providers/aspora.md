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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.aspora.com/
- group: company
  title: ''
  type: Blog
  url: https://www.aspora.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.aspora.com/help
- group: operate
  title: ''
  type: Roadmap
  url: https://aspora.frill.co/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aspora.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aspora.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/aspora/security/aspora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aspora-domain-security.yml
created: '2026-07-17'
description: Aspora is a cross-border fintech serving the Non-Resident Indian (NRI) diaspora, offering money transfers from the USA, UK, and UAE to India at near-mid-market ("Google") rates, NRE/NRO bank account opening, and digital gold investing, with multi-currency savings, bill payments, and EMI/SIP automation on its roadmap. The company reports over 1 million users moving more than $2 billion, with proactive fraud detection, 256-bit encryption, and funds held at regulated institutions. Formerly known as Vance, Aspora is a consumer mobile application (iOS and Android) and does not publish a public developer API, SDK, or API documentation. This profile was surfaced as a Greylock portfolio company and enriched by the API Evangelist pipeline from Aspora's public web surface (identity, links, and probed domain security).
image: https://www.aspora.com/images/android-chrome-512x512.png
layout: provider
modified: '2026-07-18'
name: Aspora
nav: Providers
network: true
overview: 'Aspora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Remittances, Cross-Border Payments, and Money Transfer.


  Aspora''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 20.4
      score: 6.3
      weight: 0.15
    base: 10.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aspora/aspora-2026-07-25T201434.png
security:
- kind: domain-security
  name: Aspora Domain Security
  slug: aspora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aspora
tags:
- Company
- Fintech
- Remittances
- Cross-Border Payments
- Money Transfer
- Banking
- Digital Gold
- Consumer Finance
- India
website: https://www.aspora.com/
---
