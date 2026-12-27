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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Stellate public GraphQL API at graph.stellate.co enables programmatic access to organizational and service-level data. It supports querying organizations and their associated services, with authen
  name: Stellate GraphQL API
  slug: graphql-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/stellate/security/stellate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stellate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stellate/security/stellate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stellate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stellate/security/stellate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stellate.co
- group: docs
  title: ''
  type: Documentation
  url: https://stellate.co/docs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stellatehq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StellateHQ
- group: commercial
  title: ''
  type: Pricing
  url: https://stellate.co/pricing
- group: commercial
  href: https://artifacts.apis.io/stellate/plans/stellate-plans.md
  title: ''
  type: Plans
  url: plans/stellate-plans.md
- group: operate
  href: https://artifacts.apis.io/stellate/rate-limits/stellate-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/stellate-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/stellate/finops/stellate-finops.md
  title: ''
  type: FinOps
  url: finops/stellate-finops.md
- group: company
  title: ''
  type: Blog
  url: https://stellate.co/blog
- group: other
  href: https://artifacts.apis.io/stellate/compliance/stellate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/stellate-compliance.yml
created: 2026-06-14
description: Stellate is a GraphQL edge caching and API management platform that caches GraphQL query results at 60 data centers worldwide, reducing origin traffic by up to 95% and delivering responses in milliseconds. The platform provides edge caching, real-time metrics and insights, rate limiting, and security features to help teams scale, protect, and optimize their GraphQL APIs.
graphqls:
- description: The Stellate public GraphQL API at `https://graph.stellate.co` provides programmatic access to organizational and service-level data for the Stellate edge caching and API management platform. It expos
  name: Stellate GraphQL API
  slug: stellate-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stellate.png
layout: provider
modified: '2026-06-14'
name: Stellate
nav: Providers
network: true
overview: 'Stellate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, CDN, Edge Caching, API Management, and Rate Limiting.


  Stellate''s developer surface includes documentation, pricing, engineering blog, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 24.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 25.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stellate/stellate-2026-06-20T194539.png
security:
- kind: domain-security
  name: Stellate Domain Security
  slug: stellate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stellate Vulnerability Disclosure
  slug: stellate-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Stellate Trust Center
  slug: stellate-trust-center
  summary_line: SOC 2
slug: stellate
tags:
- GraphQL
- CDN
- Edge Caching
- API Management
- Rate Limiting
- GraphQL Security
- Developer Tools
website: https://stellate.co
---
