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
  href: https://artifacts.apis.io/bitaccess/security/bitaccess-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitaccess-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitaccess.ca/
- group: build
  href: https://artifacts.apis.io/bitaccess/packages/bitaccess-packages.yml
  title: ''
  type: Packages
  url: packages/bitaccess-packages.yml
- group: build
  href: https://artifacts.apis.io/bitaccess/packages/bitaccess-packages.yml
  title: ''
  type: SDKs
  url: packages/bitaccess-packages.yml
- group: agent
  href: https://artifacts.apis.io/bitaccess/well-known/bitaccess-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitaccess-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bitaccess/llms/bitaccess-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitaccess-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://www.bitaccessbtm.com/cash-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitaccess
- group: company
  title: ''
  type: Blog
  url: https://bitaccess.ca/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitaccess.com/privacy-policy
created: '2026-07-17'
description: Bitaccess is a Canadian blockchain company (Ottawa, founded 2013, Y Combinator) that builds the enterprise software and hardware powering Bitcoin ATM (BTM) operations and fintech businesses in more than 15 countries. Its stack includes the Bitaccess BTM operating software, the Cash API for cash-in and cash-out crypto transaction flows, and the Catena blockchain suite for publishing complex datasets to public or private blockchains via smart contracts. Bitaccess maintains an in-house HD/multisig enterprise wallet built for high-velocity applications and publishes first-party open-source client libraries under the npm @bitaccess scope and the github.com/bitaccess organization, led by the coinlib unified Node.js/TypeScript crypto-payments library. Surfaced as a portfolio company of Pantera Capital.
image: https://bitaccess.ca/wp-content/uploads/2021/03/bitaccess-logo.png
layout: provider
modified: '2026-07-18'
name: BitAccess
nav: Providers
network: true
overview: 'BitAccess is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Bitcoin, and Bitcoin ATM.


  BitAccess'' developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.25
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.2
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
screenshot: https://apis.io/screenshots/bitaccess/bitaccess-2026-07-25T203126.png
security:
- kind: domain-security
  name: BitAccess Domain Security
  slug: bitaccess-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bitaccess
tags:
- Company
- Cryptocurrency
- Blockchain
- Bitcoin
- Bitcoin ATM
- Payments
- Fintech
- KYC
- Canada
website: https://bitaccess.ca/
---
