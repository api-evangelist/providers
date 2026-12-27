---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API for institutional custody (Taurus-PROTECT) and tokenization / digital asset issuance (Taurus-CAPITAL). Bearer + HMAC request signing, versioned under /api/rest/v1/, cursor-based pagination, g
  name: Taurus-PROTECT & Taurus-CAPITAL API
  slug: taurus-protect-taurus-capital-api
- description: Blockchain node and indexing services providing normalized access to on-chain data across dozens of supported protocols.
  name: Taurus-EXPLORER API
  slug: taurus-explorer-api
- description: Institutional trading infrastructure with deep liquidity and institutional-grade execution, accessible over both a REST API and the FIX protocol.
  name: Taurus-PRIME API
  slug: taurus-prime-api
artifact_total: 8
asyncapis:
- description: ''
  name: Taurus Protect Webhooks
  slug: taurus-protect-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.taurushq.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.taurushq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.taurushq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.taurushq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.taurushq.com/protect-capital/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.taurushq.com/protect-capital/docs/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taurushq-io
- group: auth
  href: https://artifacts.apis.io/taurus/authentication/taurus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taurus-authentication.yml
- group: design
  href: https://artifacts.apis.io/taurus/conventions/taurus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taurus-conventions.yml
- group: build
  href: https://artifacts.apis.io/taurus/packages/taurus-packages.yml
  title: ''
  type: SDKs
  url: packages/taurus-packages.yml
- group: build
  href: https://artifacts.apis.io/taurus/packages/taurus-packages.yml
  title: ''
  type: Packages
  url: packages/taurus-packages.yml
- group: design
  href: https://artifacts.apis.io/taurus/errors/taurus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taurus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taurus/lifecycle/taurus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taurus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/taurus/conformance/taurus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taurus-conformance.yml
- group: auth
  href: https://artifacts.apis.io/taurus/security/taurus-trust-center.yml
  title: ''
  type: Compliance
  url: security/taurus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taurus/security/taurus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taurus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taurus/security/taurus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taurus-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.taurushq.com/security
- group: auth
  href: https://artifacts.apis.io/taurus/well-known/taurus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taurus-security.txt
- group: agent
  href: https://artifacts.apis.io/taurus/well-known/taurus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taurus-well-known.yml
- group: auth
  href: https://artifacts.apis.io/taurus/security/taurus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taurus-domain-security.yml
- group: design
  href: https://artifacts.apis.io/taurus/asyncapi/taurus-protect-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/taurus-protect-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/taurus/llms/taurus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taurus-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://ch.linkedin.com/company/taurus-sa
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/taurus_hq
- group: other
  href: https://artifacts.apis.io/taurus/compliance/taurus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taurus-compliance.yml
created: '2026-07-17'
description: 'Taurus SA (Taurus HQ) is a Geneva-based digital asset infrastructure provider for banks and financial institutions. Its platform spans four institutional products exposed through APIs: Taurus-PROTECT (bank-grade custody of cryptocurrencies, digital assets, and private keys secured in FIPS 140-2 Level 3 HSMs), Taurus-CAPITAL (issuance and lifecycle management of tokenized securities and digital assets), Taurus-EXPLORER (blockchain node and indexing services across dozens of protocols), and Taurus-PRIME (institutional trading connectivity with deep liquidity via REST and FIX). The Taurus-PROTECT REST API (versioned /api/rest/v1/) uses bearer plus HMAC request signing, cursor-based pagination, and governance rules enforced by digital signatures, with first-party Java, Go, Python, and TypeScript SDKs, OIDC/SAML SSO, and SCIM provisioning.'
image: https://taurushq.com/img/brand@2x.png
layout: provider
modified: '2026-10-06'
name: Taurus
nav: Providers
network: true
overview: 'Taurus is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Assets, Cryptocurrency, Custody, and Tokenization.


  The Taurus catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Taurus'' developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, and 21 more developer resources.'
random_paper: 36
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 20.6
      score: 35.8
      weight: 0.15
    base: 37.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 58.1
    discoverability: 78.6
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 39.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taurus/taurus-2026-09-02T162612.png
security:
- kind: authentication
  name: Taurus Authentication
  slug: taurus-authentication
  summary_line: http/hmac/openIdConnect/saml · 3 schemes
- kind: domain-security
  name: Taurus Domain Security
  slug: taurus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Taurus Vulnerability Disclosure
  slug: taurus-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Taurus Trust Center
  slug: taurus-trust-center
  summary_line: ISAE 3402 Type II, FIPS 140-2 Level 3, CMTA DACS, ISO 27001
slug: taurus
tags:
- Company
- Digital Assets
- Cryptocurrency
- Custody
- Tokenization
- Blockchain
- Trading
- Financial Services
- Fintech
- Institutional
website: https://www.taurushq.com/
---
