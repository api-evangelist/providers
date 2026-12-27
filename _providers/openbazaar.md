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
  href: https://artifacts.apis.io/openbazaar/security/openbazaar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openbazaar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openbazaar.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenBazaar
created: '2026-07-17'
description: OpenBazaar is an open-source, decentralized peer-to-peer marketplace protocol that let buyers and sellers trade goods and services directly with one another using cryptocurrency, with no central company, listing fees, or intermediaries taking a cut. Trades were coordinated over a distributed network built on IPFS and libp2p, settled with Bitcoin and other cryptocurrencies, and secured with multisignature escrow and third-party moderation. The project originated from the DarkMarket proof-of-concept and was developed and funded by the company OB1 (backed by a16z, Union Square Ventures, and others). The OpenBazaar server daemon exposed a local JSON REST API on the node that desktop, mobile, and web clients used to manage listings, orders, wallets, and profiles. OB1 wound down commercial operations and the hosted services in early 2021, and the code was open-sourced to the community. The openbazaar.org site now advertises an in-development "OpenBazaar 3.0" successor, and the GitHub
  organization hosts the legacy Python (1.0) and Go (2.0) daemons alongside newer Rust and browser-based clients.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openbazaar.png
layout: provider
modified: '2026-07-20'
name: OpenBazaar
nav: Providers
network: true
overview: OpenBazaar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Decentralized, Peer-to-Peer, and Cryptocurrency.
random_paper: 19
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.34
  coverage:
    artifact_dirs: 5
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
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openbazaar/openbazaar-2026-08-07T190534.png
security:
- kind: domain-security
  name: OpenBazaar Domain Security
  slug: openbazaar-domain-security
  summary_line: TLSv1.3 · HSTS
slug: openbazaar
tags:
- Company
- Marketplace
- Decentralized
- Peer-to-Peer
- Cryptocurrency
- Bitcoin
- E-Commerce
- Open Source
- Blockchain
website: https://openbazaar.org
---
