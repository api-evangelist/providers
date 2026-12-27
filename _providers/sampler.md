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
  href: https://artifacts.apis.io/sampler/security/sampler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sampler-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sampler.io
coverage:
  checked: '2026-08-12'
  detail: Sampler (The Sampler App Inc., Toronto) filed for bankruptcy on 2024-06-27 and ceased operations, and its estate is now fully decommissioned — sampler.io and www.sampler.io terminate the TLS handshake with an internal-error alert before any HTTP request is sent (reproduced from three independent SSL stacks), api.sampler.io still resolves to three stale AWS EC2 addresses that refuse every connection on tcp/80 and tcp/443, and docs./developers./app.sampler.io are NXDOMAIN, so there is no surface left to profile.
  evidence:
  - status: 0
    url: https://sampler.io/
  - status: 0
    url: https://www.sampler.io/
  - status: 0
    url: https://api.sampler.io/openapi.json
  - status: 301
    url: http://sampler.io/
  - status: 404
    url: https://www.sampler.io/.well-known/security.txt
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Sampler (The Sampler App Inc., Toronto) was a digital product-sampling platform used by consumer packaged goods (CPG) and retail brands to run targeted sample-distribution campaigns, collect first-party consumer data and reviews, and measure the impact of sampling on purchase behavior. Founded in 2013, it acquired Abeo and AdMass in 2023 and served brands including Procter & Gamble, Unilever, L''Oreal, Nestle and PepsiCo. THE COMPANY IS DEFUNCT: it filed for bankruptcy on 2024-06-27 with CAD 12.9M in liabilities against roughly CAD 300K in assets, and ceased operations. As of 2026-08-12 the entire estate is decommissioned — sampler.io and www.sampler.io fail the TLS handshake outright, api.sampler.io retains stale DNS records whose hosts refuse all connections, and every documentation or developer subdomain is NXDOMAIN. Sampler never published a public developer API, developer portal, documentation host, OpenAPI, or machine discovery surface; the api.sampler.io/v1/ endpoints
  visible in archived crawls were the private backend of its consumer claim widget and admin console, not a documented developer product.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sampler.png
layout: provider
modified: '2026-09-15'
name: Sampler
nav: Providers
network: true
overview: Sampler is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Product Sampling, Consumer Packaged Goods, and Advertising.
random_paper: 36
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sampler Domain Security
  slug: sampler-domain-security
  summary_line: DMARC
slug: sampler
tags:
- Company
- Marketing
- Product Sampling
- Consumer Packaged Goods
- Advertising
- Software-as-a-Service
- Defunct
- Retail
website: https://sampler.io
---
