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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/aven/security/aven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aven-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aven.com/
- group: operate
  title: ''
  type: Support
  url: https://www.aven.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.aven.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aven.com/privacy
created: '2026-07-17'
description: Aven is a consumer fintech that issues a home-equity-backed Visa credit card, letting homeowners tap their home equity (a HELOC) through a card with credit-card convenience at lower, home-equity-secured rates. Its product line spans the Aven HELOC card, a Bitcoin-backed Visa card, and educational tooling such as a payment calculator, positioning itself as an AI-driven "machine bank." Founded in the fintech sector and backed by Electric Capital, Founders Fund, General Catalyst, GGV Capital, and Khosla Ventures, Aven operates a consumer marketing and account-servicing web presence at aven.com. As of this enrichment pass Aven publishes no public developer API, developer portal, OpenAPI/AsyncAPI specification, SDKs, or MCP server; this profile captures its verifiable public identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aven.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.aven.com over HTTP.
  name: Aven MCP Server
  slug: aven
modified: '2026-07-18'
name: Aven
nav: Providers
network: true
overview: 'Aven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Lending, and Home Equity.


  Aven''s developer surface includes support, engineering blog, and 3 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 8.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aven/aven-2026-07-25T201931.png
security:
- kind: domain-security
  name: Aven Domain Security
  slug: aven-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aven
tags:
- Company
- Fintech
- Financial Services
- Lending
- Home Equity
- HELOC
- Credit Cards
- Consumer Finance
- Banking
website: https://www.aven.com/
---
