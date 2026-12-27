---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Tie Agentic Access
  operation_count: 21
  slug: the-tie-agentic-access
  summary_line: 21 operations
api_count: 5
apis:
- baseURL: https://api-thetie.io
  baseurl_source: declared
  description: Quantitative data endpoints for cryptocurrency analysis and reference data
  name: The Tie Quant API
  slug: the-tie-quant-api
- baseURL: https://api-thetie.io/v3/quant
  baseurl_source: declared
  description: Token unlock and vesting schedule endpoints
  name: The Tie Unlocks API
  slug: the-tie-unlocks-api
artifact_total: 29
common:
- group: build
  href: https://artifacts.apis.io/the-tie/integrations/the-tie-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/the-tie-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/the-tie/agentic-access/the-tie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-tie-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/the-tie/rate-limits/the-tie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-tie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-tie/plans/the-tie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-tie-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/the-tie/rules/the-tie-rules.yml
  title: ''
  type: Spectral
  url: rules/the-tie-rules.yml
- group: design
  href: https://artifacts.apis.io/the-tie/json-ld/the-tie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/the-tie-context.jsonld
- group: design
  href: https://artifacts.apis.io/the-tie/vocabulary/the-tie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/the-tie-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/the-tie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/the-tie/data-model/the-tie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-tie-data-model.yml
- group: design
  href: https://artifacts.apis.io/the-tie/conventions/the-tie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-tie-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-tie/lifecycle/the-tie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-tie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/the-tie/errors/the-tie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-tie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-tie/conformance/the-tie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-tie-conformance.yml
- group: other
  href: https://artifacts.apis.io/the-tie/overlays/the-tie-fundraising-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/the-tie-fundraising-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/the-tie/llms/the-tie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-tie-llms.txt
- group: other
  href: https://artifacts.apis.io/the-tie/hosts/the-tie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-tie-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-tie/vendors/the-tie-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-tie-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-tie/authentication/the-tie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-tie-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.thetie.io/
- group: auth
  href: https://artifacts.apis.io/the-tie/security/the-tie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-tie-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.thetie.io/solutions/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thetie.io/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.thetie.io/reference
- group: auth
  title: ''
  type: Authentication
  url: https://docs.thetie.io/reference/authentication
- group: company
  title: ''
  type: Blog
  url: https://www.thetie.io/insights
- group: company
  title: ''
  type: Newsroom
  url: https://www.thetie.io/solutions/api/news
- group: operate
  title: ''
  type: Support
  url: https://www.thetie.io/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.thetie.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thetie.io/solutions/tim/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thetie.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thetie.io/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thetie
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/thetieio
created: '2026-12-23'
description: The Tie is a digital asset intelligence and infrastructure company serving institutions such as funds and banks. It provides market and commercial intelligence through The Tie Terminal, alternative crypto data via its Data APIs (markets, derivatives, news, on-chain, developer, social and sentiment data), Staking Rewards ratings, The Tie Atlas, staking infrastructure, capital markets advisory through The Tie Capital, compliant communications via The Tie Instant Messenger (TIM), and institutional conferences.
image: https://cdn.prod.website-files.com/69387cd776a03a688f685128/6a85c3c1bbc7b8a6ed9a601c_The_Tie.png
json_schemas:
- name: AssetTaxonomyData
  property_count: 7
  slug: the-tie-asset-taxonomy-data
- name: AssetTaxonomyDataWithTimestamp
  property_count: 8
  slug: the-tie-asset-taxonomy-data-with-timestamp
- name: CoinsData
  property_count: 0
  slug: the-tie-coins-data
- name: EventsData
  property_count: 0
  slug: the-tie-events-data
- name: FormattedResponse
  property_count: 4
  slug: the-tie-formatted-response
- name: HoldersData
  property_count: 0
  slug: the-tie-holders-data
- name: InvestorsData
  property_count: 0
  slug: the-tie-investors-data
- name: NewsCollectionItem
  property_count: 2
  slug: the-tie-news-collection-item
- name: NewsSourceItem
  property_count: 2
  slug: the-tie-news-source-item
- name: NewsTagItem
  property_count: 4
  slug: the-tie-news-tag-item
- name: PaginatedFormattedResponse
  property_count: 6
  slug: the-tie-paginated-formatted-response
- name: PaginationInfo
  property_count: 5
  slug: the-tie-pagination-info
- name: QuantFundraisingInvestor
  property_count: 26
  slug: the-tie-quant-fundraising-investor
- name: QuantFundraisingRound
  property_count: 23
  slug: the-tie-quant-fundraising-round
- name: QuantMergerAcquisition
  property_count: 12
  slug: the-tie-quant-merger-acquisition
- name: SentimentRecord
  property_count: 27
  slug: the-tie-sentiment-record
- name: TaxonomyMetadata
  property_count: 4
  slug: the-tie-taxonomy-metadata
- name: VestingData
  property_count: 0
  slug: the-tie-vesting-data
jsonld:
- class_count: 12
  name: The Tie Context
  property_count: 102
  slug: the-tie-context
layout: provider
modified: '2026-12-24'
name: The Tie
nav: Providers
network: true
overview: 'The Tie publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Quant API and Unlocks API. Tagged areas include Company, Cryptocurrency, Digital Assets, Market Data, and Sentiment Analysis.


  The The Tie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Tie''s developer surface includes authentication, documentation, API reference, engineering blog, support, pricing, and 27 more developer resources.'
plans:
- name: The Tie Plans Pricing
  plan_count: 3
  slug: the-tie-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: The Tie Rate Limits
  slug: the-tie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: The Tie API Rules
  rule_count: 50
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 9
  slug: the-tie-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.6
      score: 26.1
      weight: 0.15
    base: 54.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.83
  coverage:
    artifact_dirs: 29
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 45.9
    discoverability: 80.4
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: The Tie Authentication
  slug: the-tie-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The Tie Domain Security
  slug: the-tie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: the-tie-asset-taxonomy
  slug: the-tie-asset-taxonomy
  url: https://artifacts.apis.io/the-tie/skills/the-tie-asset-taxonomy.md
- name: the-tie-crypto-news-sentiment
  slug: the-tie-crypto-news-sentiment
  url: https://artifacts.apis.io/the-tie/skills/the-tie-crypto-news-sentiment.md
slug: the-tie
tags:
- Company
- Cryptocurrency
- Digital Assets
- Market Data
- Sentiment Analysis
- Financial Data
- Blockchain
- Staking
website: https://www.thetie.io/
---
