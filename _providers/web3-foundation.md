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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/web3foundation
- group: company
  title: ''
  type: Website
  url: https://web3.foundation
- group: docs
  title: ''
  type: Documentation
  url: https://education.web3.foundation
- group: company
  title: ''
  type: Blog
  url: https://medium.com/web3foundation/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/w3f
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://web3.foundation/privacy-and-cookies/
- group: auth
  href: https://artifacts.apis.io/web3-foundation/well-known/web3-foundation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/web3-foundation-security.txt
- group: agent
  href: https://artifacts.apis.io/web3-foundation/well-known/web3-foundation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/web3-foundation-well-known.yml
- group: auth
  href: https://artifacts.apis.io/web3-foundation/security/web3-foundation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/web3-foundation-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://web3.foundation/security-report/
- group: auth
  href: https://artifacts.apis.io/web3-foundation/security/web3-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/web3-foundation-domain-security.yml
- group: other
  href: https://artifacts.apis.io/web3-foundation/privacy/web3-foundation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/web3-foundation-privacy-policy.yml
created: '2026-07-17'
description: 'Web3 Foundation is a Swiss nonprofit founded in 2017 by Gavin Wood that funds research and development teams building the foundation of a decentralized web (Web3). It stewards and supports the Polkadot and Kusama networks, operates a research hub and an education/wiki program, and historically ran the Web3 Foundation Grants Program (now discontinued) to seed open-source software and protocol research. It is a funding and research organization rather than a traditional API provider: it publishes no public REST/OpenAPI surface, but does maintain an RFC 9116 security.txt and a coordinated vulnerability-disclosure program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/web3-foundation.png
layout: provider
modified: '2026-10-06'
name: Web3 Foundation
nav: Providers
network: true
overview: 'Web3 Foundation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Web3, Blockchain, and Polkadot.


  Web3 Foundation''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.91
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/web3-foundation/web3-foundation-2026-09-02T170525.png
security:
- kind: domain-security
  name: Web3 Foundation Domain Security
  slug: web3-foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Web3 Foundation Vulnerability Disclosure
  slug: web3-foundation-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: web3-foundation
tags:
- Company
- Infrastructure
- Web3
- Blockchain
- Polkadot
- Kusama
- Research
- Grants
- Decentralization
- Non-Profit
website: https://web3.foundation
---
