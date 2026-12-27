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
  - sandbox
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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/caimitech/security/caimitech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caimitech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caimitech.com
- group: company
  title: Wacai
  type: Website
  url: https://www.wacai.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wacai
- group: docs
  title: Wacai Open Platform SDK docs
  type: Documentation
  url: https://github.com/wacai/wacai-open-sdk
- group: build
  href: https://artifacts.apis.io/caimitech/packages/caimitech-packages.yml
  title: ''
  type: Packages
  url: packages/caimitech-packages.yml
- group: build
  href: https://artifacts.apis.io/caimitech/packages/caimitech-packages.yml
  title: ''
  type: SDKs
  url: packages/caimitech-packages.yml
- group: auth
  href: https://artifacts.apis.io/caimitech/authentication/caimitech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/caimitech-authentication.yml
- group: design
  href: https://artifacts.apis.io/caimitech/conventions/caimitech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/caimitech-conventions.yml
- group: start
  href: https://artifacts.apis.io/caimitech/sandbox/caimitech-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/caimitech-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/caimitech/llms/caimitech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caimitech-llms.txt
created: '2026-07-17'
description: caimitech.com is the domain of Wacai (挖财, Hangzhou Wacai Network Technology Co.), a Chinese personal-finance and wealth-management company founded in 2009 that offers accounting/bookkeeping apps, personal financial management (PFM) tools, wealth-management services, and credit solutions. Its developer surface is the Wacai Open Platform (挖财开放平台) — an HMAC-signed API gateway addressed by (api_name, api_version) pairs rather than REST paths, with first-party client SDKs in Java (published to Maven Central under com.wacai), Node.js, PHP, Go, and C#, plus a separate topic-based message gateway (pull/ack). Access uses an app_key/app_secret credential with MAC or RSA request signing and an optional token service. No OpenAPI document is published; this profile was enriched from the provider's public GitHub SDKs and package registries.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caimitech.png
layout: provider
modified: '2026-07-18'
name: caimitech
nav: Providers
network: true
overview: 'caimitech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Personal Finance, Wealth Management, and Accounting.


  caimitech''s developer surface includes documentation, authentication, sandbox, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 13.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.05
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 12.0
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
screenshot: https://apis.io/screenshots/caimitech/caimitech-2026-07-25T204219.png
security:
- kind: authentication
  name: caimitech Authentication
  slug: caimitech-authentication
  summary_line: app-credential/request-signature/bearer-token · 3 schemes
- kind: domain-security
  name: caimitech Domain Security
  slug: caimitech-domain-security
  summary_line: TLSv1.2 · DNSSEC
slug: caimitech
tags:
- Company
- Fintech
- Personal Finance
- Wealth Management
- Accounting
- Credit
- Open Platform
- API Gateway
- China
website: https://caimitech.com
---
