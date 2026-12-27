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
api_count: 1
apis:
- description: SentimentFeed offers real‑time market sentiment data via a public feed without authentication.
  name: SentimentFeed API
  slug: sentimentfeed-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sentimentfeed-com/llms/sentimentfeed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sentimentfeed-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sentimentfeed-com/hosts/sentimentfeed-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sentimentfeed-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sentimentfeed-com/vendors/sentimentfeed-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sentimentfeed-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sentimentfeed-com/security/sentimentfeed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentimentfeed-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentimentfeed.com
- group: docs
  title: ''
  type: Documentation
  url: https://sentimentfeed.com/about.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sentimentfeed.com/privacy.html
- group: operate
  title: ''
  type: Contact
  url: https://sentimentfeed.com/contact.html
coverage:
  checked: '2026-11-22'
  detail: Provider documentation offers only HTML pages and no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 0
    url: https://api.sentimentfeed.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: SentimentFeed provides a real‑time stock market sentiment dashboard that reads news feeds hourly, scores tickers, sectors, themes and overall market mood, and republishes the results as a single page feed. The service offers CSV, JSON and XML data streams without authentication, delivering sentiment, systemic risk, market regime, sector rotation and tail‑risk indicators for equities.
layout: provider
modified: '2026-11-22'
name: SentimentFeed
nav: Providers
network: true
overview: 'SentimentFeed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Stock Market, Sentiment Analysis, and Data.


  SentimentFeed''s developer surface includes documentation and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SentimentFeed Domain Security
  slug: sentimentfeed-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sentimentfeed-com
tags:
- Company
- Finance
- Stock Market
- Sentiment Analysis
- Data
website: https://sentimentfeed.com
---
