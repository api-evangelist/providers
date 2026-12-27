---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nexus Mutual Agentic Access
  operation_count: 6
  slug: nexus-mutual-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.nexusmutual.io/v2
  baseurl_source: declared
  conformant_ops: 4
  description: The Capacity API from Nexus Mutual — 4 operation(s) for capacity.
  name: Nexus Mutual Capacity API
  slug: nexus-mutual-capacity-api
- baseURL: https://api.nexusmutual.io/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Pricing API from Nexus Mutual — 1 operation(s) for pricing.
  name: Nexus Mutual Pricing API
  slug: nexus-mutual-pricing-api
- baseURL: https://api.nexusmutual.io/v2
  baseurl_source: declared
  description: The Quote API from Nexus Mutual — 1 operation(s) for quote.
  name: Nexus Mutual Quote API
  slug: nexus-mutual-quote-api
artifact_total: 22
collections:
- collection_type: open
  name: Cover Router Capacity API
  slug: open-nexus-mutual-capacity-api
- collection_type: open
  name: Cover Router Capacity Pricing API
  slug: open-nexus-mutual-pricing-api
- collection_type: open
  name: Cover Router Capacity Quote API
  slug: open-nexus-mutual-quote-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.nexusmutual.io/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/NexusMutual/cover-router/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/NexusMutual/cover-router/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/NexusMutual/.github/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/NexusMutual/cover-router/blob/dev/LICENSE
- group: agent
  href: https://artifacts.apis.io/nexus-mutual/agentic-access/nexus-mutual-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexus-mutual-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nexus-mutual/security/nexus-mutual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexus-mutual-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://nexusmutual.io/plans/
- group: operate
  title: ''
  type: RateLimits
  url: https://nexusmutual.io/rate-limits/
- group: commercial
  title: ''
  type: FinOps
  url: https://nexusmutual.io/finops/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NexusMutual
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://v2.nexusmutual.io/assets/Privacy-Policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://v2.nexusmutual.io/assets/Terms-of-Use.pdf
- group: operate
  title: ''
  type: StatusPage
  url: https://dune.com/nexus_mutual
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexusmutual.io/
- group: build
  title: ''
  type: SDKs
  url: https://sdk.nexusmutual.io/
- group: auth
  title: ''
  type: BugBounty
  url: https://immunefi.com/bounty/nexusmutual/
- group: auth
  title: ''
  type: Security
  url: https://docs.nexusmutual.io/resources/audits-and-security/
- group: other
  title: ''
  type: DataAnalytics
  url: https://dune.com/nexus_mutual
- group: other
  title: ''
  type: Application
  url: https://app.nexusmutual.io/
- group: company
  title: ''
  type: Blog
  url: https://nexusmutual.io/blog
- group: commercial
  href: https://artifacts.apis.io/nexus-mutual/terms/nexus-mutual-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexus-mutual-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexus-mutual/privacy/nexus-mutual-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexus-mutual-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/nexus-mutual/data-license/nexus-mutual-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexus-mutual-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nexusmutual/nexus-mutual-plugin
created: '2019-01-01'
description: Nexus Mutual is a decentralized insurance protocol built on Ethereum that enables members to share risk through a discretionary mutual structure. Since 2019 it has provided over 10,000 covers protecting more than $6 billion in crypto assets against smart contract hacks, custody failure, slashing events, depeg occurrences, and bespoke protocol risks. The public Cover Router REST API exposes endpoints for querying quote pricing, per-product and per-pool capacity, and the full product catalogue, enabling third-party frontends and integrators to build point-of-sale cover purchase flows on top of the Nexus Mutual protocol.
examples:
- key_count: 3
  name: Get Capacity All Products
  slug: get-capacity-all-products
- key_count: 3
  name: Get Pool Capacity
  slug: get-pool-capacity
- key_count: 3
  name: Get Pricing
  slug: get-pricing
- key_count: 3
  name: Get Product Capacity
  slug: get-product-capacity
- key_count: 3
  name: Get Quote
  slug: get-quote
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: Nexus Mutual exposes on-chain protocol data through a community-maintained subgraph
  name: Nexus Mutual GraphQL (The Graph Subgraph)
  slug: nexus-mutual-graphql
image: https://nexusmutual.io/favicon.ico
json_schemas:
- name: CapacityResult
  property_count: 5
  slug: CapacityResult
- name: PricingResult
  property_count: 3
  slug: PricingResult
- name: QuoteResponse
  property_count: 1
  slug: QuoteResponse
jsonld:
- class_count: 0
  name: context Context
  property_count: 35
  slug: context
layout: provider
modified: '2026-06-14'
name: Nexus Mutual
nav: Providers
network: true
overview: 'Nexus Mutual publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Capacity API, Pricing API, and Quote API. Tagged areas include Decentralized Insurance, DeFi, Ethereum, Smart Contract Cover, and Crypto Insurance.


  The Nexus Mutual catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nexus Mutual''s developer surface includes documentation, engineering blog, and 23 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 32
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Nexus Mutual — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: nexus-mutual-jsonschema-spectral-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: base
      contribution: 1.02
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 39.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 59.4
    developer_ergonomics: 24.9
    discoverability: 67.9
    operational_transparency: 42.9
  open_source:
    applies: true
    score: 50.0
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nexus-mutual/nexus-mutual-2026-06-20T190302.png
security:
- kind: domain-security
  name: Nexus Mutual Domain Security
  slug: nexus-mutual-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nexus-mutual
tags:
- Decentralized Insurance
- DeFi
- Ethereum
- Smart Contract Cover
- Crypto Insurance
- Protocol Protection
- Staking
- Claims
website: https://www.nexusmutual.io/
---
