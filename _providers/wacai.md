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
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner-facing API gateway for the Wacai open platform. Callers POST JSON to a single gateway entry, addressing operations by (apiName, apiVersion) and authenticating with appKey/appSecret HMAC reques
  name: Wacai Open API Gateway
  slug: wacai-open-api-gateway
artifact_total: 3
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/wacai/wacai-open-sdk/issues
- group: auth
  href: https://artifacts.apis.io/wacai/security/wacai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wacai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wacai.com
- group: company
  title: ''
  type: About
  url: https://www.wacai.com/intro/aboutus.jsp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wacai
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/wacai/wacai-open-sdk/tree/master/doc
- group: build
  href: https://artifacts.apis.io/wacai/packages/wacai-packages.yml
  title: ''
  type: Packages
  url: packages/wacai-packages.yml
- group: build
  href: https://artifacts.apis.io/wacai/packages/wacai-packages.yml
  title: ''
  type: SDKs
  url: packages/wacai-packages.yml
- group: auth
  href: https://artifacts.apis.io/wacai/authentication/wacai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wacai-authentication.yml
- group: design
  href: https://artifacts.apis.io/wacai/conventions/wacai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wacai-conventions.yml
- group: agent
  href: https://artifacts.apis.io/wacai/well-known/wacai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wacai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/wacai/llms/wacai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wacai-llms.txt
created: '2026-07-17'
description: Wacai (挖财, Hangzhou Wacai Network Technology Co., Ltd.) is a Chinese fintech and personal-finance company founded in 2009, best known for its "挖财记账" personal accounting and bookkeeping app and its internet wealth-management platform. Beyond its consumer apps, Wacai operates a partner-facing open API gateway (挖财开放平台) at open.wacai.com that exposes services through a single JSON-over-HTTPS entry point using appKey/appSecret signed requests, with official client SDKs published for Java (Maven Central), Node.js, PHP, Go, and C#. It was surfaced as a portfolio company of Qiming Venture Partners.
image: https://www.wacai.com/website/favicon.ico
layout: provider
modified: '2026-07-21'
name: wacai
nav: Providers
network: true
overview: 'wacai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Personal Finance, Accounting, and Wealth Management.


  wacai''s developer surface includes documentation, authentication, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.43
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wacai/wacai-2026-09-02T170353.png
security:
- kind: authentication
  name: wacai Authentication
  slug: wacai-authentication
  summary_line: apiKey/hmac-signature · 2 schemes
- kind: domain-security
  name: wacai Domain Security
  slug: wacai-domain-security
  summary_line: TLSv1.2 · DNSSEC
slug: wacai
tags:
- Company
- Fintech
- Personal Finance
- Accounting
- Wealth Management
- Open Platform
- API Gateway
- China
website: https://www.wacai.com
---
