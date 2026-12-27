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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The primary Santiment GraphQL API giving developers programmatic access to on-chain metrics, social sentiment, developer activity, and price data for 2,800+ crypto assets. Supports timeseries queries '
  name: SanAPI
  slug: sanapi
- description: A Google Sheets plugin that exposes Santiment metric data directly inside spreadsheets using simple sheet functions. Requires a Santiment API key and a Sanbase subscription. Ideal for analysts who pre
  name: Sansheets
  slug: sansheets
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.santiment.net/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/santiment/sanpy/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/santiment/sanpy/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/santiment/security/santiment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/santiment-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://academy.santiment.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://app.santiment.net/pricing
- group: operate
  title: ''
  type: Status
  url: https://status.santiment.net/
- group: company
  title: ''
  type: Blog
  url: https://insights.santiment.net/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/santiment
- group: commercial
  title: ''
  type: Plans
  url: https://academy.santiment.net/products-and-plans/sanapi-plans/
- group: operate
  title: ''
  type: RateLimits
  url: https://academy.santiment.net/sanapi/rate-limits/
- group: auth
  title: ''
  type: Authentication
  url: https://academy.santiment.net/products-and-plans/create-an-api-key/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://santiment.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://santiment.net/privacy/
- group: commercial
  href: https://artifacts.apis.io/santiment/terms/santiment-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/santiment-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/santiment/eligibility/santiment-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/santiment-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/santiment/data-license/santiment-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/santiment-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/santiment/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/santiment/llm_agent
created: '2026-06-14'
description: Santiment is a crypto market intelligence platform providing REST and GraphQL APIs for accessing on-chain metrics, social sentiment data, developer activity, and blockchain analytics signals. SanAPI covers 2,800+ crypto assets across 14 blockchain networks and offers more than 1,000 metrics including daily active addresses, MVRV ratio, social sentiment scores, Twitter follower counts, trending topics, developer commit activity, and labeled address intelligence spanning 75+ million Ethereum addresses and 65+ million Bitcoin addresses. Data is available via a GraphQL endpoint, a Python SDK (sanpy), S3 parquet exports, and a Google Sheets plugin.
graphqls:
- description: Santiment exposes its full platform through a single GraphQL endpoint at `https://api.santiment.net/graphql`. The API provides programmatic access to on-chain metrics, social sentiment data, developer
  name: Santiment GraphQL API
  slug: santiment-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/santiment.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
mcp_servers:
- description: Remote MCP server at api.santiment.net over HTTP; 8 tools listed.
  name: Santiment MCP Server
  slug: santiment
modified: '2026-06-14'
name: Santiment
nav: Providers
network: true
overview: 'Santiment is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including SanAPI, and 1 more. Tagged areas include Cryptocurrency, Blockchain, Market Intelligence, On-Chain Metrics, and Social Sentiment.


  The Santiment catalog on APIs.io includes 1 JSON-LD context.


  Santiment''s developer surface includes developer portal, pricing, status page, engineering blog, authentication, and 14 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: base
      contribution: -3.32
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 33.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.17
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 46.3
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 9.5
  open_source:
    applies: true
    score: 0.0
  previous_composite: 30.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/santiment/santiment-2026-06-20T193411.png
security:
- kind: domain-security
  name: Santiment Domain Security
  slug: santiment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: santiment
tags:
- Cryptocurrency
- Blockchain
- Market Intelligence
- On-Chain Metrics
- Social Sentiment
- Developer Activity
- Analytics
- GraphQL
website: https://www.santiment.net/
---
