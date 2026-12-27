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
- group: company
  title: ''
  type: Blog
  url: https://www.coinshift.xyz/blog/
- group: auth
  href: https://artifacts.apis.io/coinshift/security/coinshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinshift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coinshift.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coinshift.xyz/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coinshift.xyz/business/primer-and-peaks/first-steps
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/coinshift
- group: start
  title: ''
  type: SignUp
  url: https://coinshift.global/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coinshift.xyz/
- group: agent
  href: https://artifacts.apis.io/coinshift/llms/coinshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinshift-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.coinshift.xyz/llms.txt
- group: build
  href: https://artifacts.apis.io/coinshift/packages/coinshift-packages.yml
  title: ''
  type: Packages
  url: packages/coinshift-packages.yml
- group: design
  href: https://artifacts.apis.io/coinshift/lifecycle/coinshift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinshift-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coinshift/conformance/coinshift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinshift-conformance.yml
coverage:
  checked: '2026-08-09'
  detail: Coinshift ships only end-user software — docs.coinshift.xyz publishes a complete, crawlable llms.txt index of 136 pages and every one of them is a product walkthrough or a csUSDL/csUSDC asset explainer, with no developer portal, API reference, SDK or webhook page anywhere in it; the only HTTP backend behind the app, uspc-prod.up.railway.app, is undocumented and answers 404 NOT_FOUND to /openapi.json, /graphql, /mcp and every other discovery path.
  evidence:
  - status: 200
    url: https://docs.coinshift.xyz/llms.txt
  - status: 404
    url: https://docs.coinshift.xyz/openapi.json
  - status: 404
    url: https://uspc-prod.up.railway.app/openapi.json
  - status: 404
    url: https://uspc-prod.up.railway.app/graphql
  - status: 404
    url: https://uspc-prod.up.railway.app/mcp
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: 'Coinshift is a non-custodial, multi-chain onchain treasury management platform for startups, DAOs and crypto-native organisations, founded in 2021 as MultiSafe and built on top of Safe (Gnosis Safe) multisig accounts. The application unifies portfolio tracking across ERC-20 tokens and NFTs, multi-signature proposal and transaction workflows, mass and recurring payouts, contact and label management, CSV transaction export and cash-flow reporting, plus embedded dApp integrations for Aave, CoW Swap, 1inch, LI.FI, ParaSwap, Hedgey, Request Finance and Superfluid money streams, with Slack and Discord signing notifications. Coinshift also issues onchain yield assets — csUSDL, an ERC-4626 vault receipt token for USDL deposited into the Coinshift USDL Morpho Vault, csUSDC, the SHIFT governance token, and the iUSPC institutional credit product. Coinshift publishes no public developer API: the documentation at docs.coinshift.xyz is entirely end-user product and asset guidance, with no
  developer portal, API reference, OpenAPI, GraphQL schema or webhook catalog.'
image: https://app.coinshift.xyz/images/logo.svg
layout: provider
modified: '2026-10-06'
name: Coinshift
nav: Providers
network: true
overview: 'Coinshift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Treasury Management, Digital Assets, Decentralized Finance, and Stablecoins.


  Coinshift''s developer surface includes engineering blog, documentation, getting-started guide, support, signup flow, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 19.5
      score: 8.3
      weight: 0.15
    base: 14.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.17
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 13.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinshift/coinshift-2026-09-02T145121.png
security:
- kind: domain-security
  name: Coinshift Domain Security
  slug: coinshift-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: coinshift
tags:
- Company
- Crypto Treasury Management
- Digital Assets
- Decentralized Finance
- Stablecoins
- Multisig
- Payments
- Payouts
- Accounting
- Web3
- Ethereum
- DAOs
website: https://www.coinshift.xyz/
---
