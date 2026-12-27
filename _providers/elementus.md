---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API that resolves a batch of blockchain addresses to attribution data — beneficial owner, custodian, entity name, OFAC sanction flag and SDN name. Authenticated with an X-API-Key header. The oper
  name: Elementus Attribution API
  slug: elementus-attribution-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.elementus.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elementus-io
- group: build
  href: https://artifacts.apis.io/elementus/packages/elementus-packages.yml
  title: ''
  type: Packages
  url: packages/elementus-packages.yml
- group: auth
  href: https://artifacts.apis.io/elementus/security/elementus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elementus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/elementus/llms/elementus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elementus-llms.txt
- group: commercial
  href: https://artifacts.apis.io/elementus/plans/elementus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elementus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elementus/rate-limits/elementus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elementus-rate-limits.yml
coverage:
  checked: '2026-08-12'
  detail: Elementus' entire web surface has been withdrawn from DNS — the apex publishes no address record, www.elementus.io is NXDOMAIN, and both attribution-api.elementus.io and app.elementus.io are dangling CNAMEs to an AWS load balancer and a CloudFront distribution that no longer exist — while the zone itself stays live on Cloudflare and still routes mail to Google Workspace, so the company has parked its public presence rather than released the domain.
  evidence:
  - status: 0
    url: https://www.elementus.io/
  - status: 0
    url: https://attribution-api.elementus.io/swagger-ui
  - status: 200
    url: https://github.com/elementus-io/api-example
  reason: defunct
  state: none
created: '2026-08-12'
description: Elementus is a New York blockchain intelligence company founded in 2017 that attributes on-chain addresses to real-world entities across multiple chains, and sells that attribution graph to compliance, investigations and market-intelligence teams. Its public API surface is the Attribution API, a key-authenticated REST service at attribution-api.elementus.io that resolves batches of blockchain addresses to a beneficial owner, custodian, entity name and OFAC/SDN sanction status. As of the 2026-08-12 probe every Elementus web host — the marketing site, the app and the API — is unresolvable in DNS, so the developer surface documented here is reconstructed from the company's own public GitHub organization rather than from a live site.
image: https://avatars.githubusercontent.com/u/31413970?v=4
layout: provider
modified: '2026-08-12'
name: Elementus
nav: Providers
network: true
overview: Elementus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Cryptocurrency, Analytics, and Compliance.
plans:
- name: Elementus Plans Pricing
  plan_count: 0
  slug: elementus-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Elementus Rate Limits
  slug: elementus-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 9.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.32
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
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Elementus Authentication
  slug: elementus-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Elementus Domain Security
  slug: elementus-domain-security
  summary_line: DMARC
slug: elementus
tags:
- Company
- Blockchain
- Cryptocurrency
- Analytics
- Compliance
- Financial Crime
- Sanctions Screening
- Data
- Web3
website: https://www.elementus.io/
---
