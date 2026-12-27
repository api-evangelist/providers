---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bikky provides push-button API integrations with leading POS, online ordering, loyalty, and marketing providers, sending data in real time for most POS and ordering sources and nightly for reservation
  name: Bikky Integrations
  slug: rest-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/bikky/security/bikky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bikky-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bikky/security/bikky-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bikky-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.bikky.com/
- group: design
  href: https://artifacts.apis.io/bikky/conformance/bikky-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bikky-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/bikky/plans/bikky-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bikky-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bikky/rate-limits/bikky-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bikky-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/bikky/llms/bikky-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bikky-llms.txt
- group: company
  title: ''
  type: Website
  url: https://bikky.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bikky.com/integrations
- group: start
  title: ''
  type: Login
  url: https://app.bikky.com
- group: operate
  title: ''
  type: Support
  url: https://www.bikky.com/learn-more
- group: company
  title: ''
  type: Blog
  url: https://www.bikky.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bikky.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bikky.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bikky-inc
- group: commercial
  href: https://artifacts.apis.io/bikky/terms/bikky-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bikky-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bikky/privacy/bikky-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bikky-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bikky/compliance/bikky-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bikky-compliance.yml
- group: other
  href: https://artifacts.apis.io/bikky/eligibility/bikky-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bikky-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bikky/data-license/bikky-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bikky-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Bikky markets "push-button API integrations" and a live API host is running — api.bikky.com is an AWS load balancer that answers on every request — but no reference, spec or key-issuance path is published anywhere, and the integrations page routes data access through "our sales and engineering team" before a contract is signed.
  evidence:
  - status: 404
    url: https://api.bikky.com/openapi.json
  - status: 404
    url: https://www.bikky.com/developers
  - status: 200
    url: https://www.bikky.com/integrations
  - status: 404
    url: https://www.bikky.com/pricing
  reason: sales-gate
  state: gated
created: '2026-06-02'
description: Bikky is a New York-based Customer Data Platform (CDP) built exclusively for large, multi-unit restaurant brands, serving thousands of locations for companies such as Bojangles, MOD Pizza, Dave's Hot Chicken, and Long John Silver's. By integrating with point-of-sale, online ordering, payment, and loyalty systems, Bikky builds a single source of truth on guests, cleaning, standardizing, and de-duplicating data to reveal behavior, frequency, lifetime value, and menu performance across channels. Bikky offers push-button API integrations with leading ordering, loyalty, and marketing providers, plus Snowflake data shares, SFTP, and CSV import for data exchange. It does not appear to publish a public, self-service developer API or documentation; integration and data access are arranged directly with Bikky.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bikky.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bikky.com over HTTP.
  name: Bikky MCP Server
  slug: bikky
modified: '2026-08-13'
name: Bikky
nav: Providers
network: true
overview: 'Bikky is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Customer Data Platform, Guest Analytics, Integration, and Marketing.


  Bikky''s developer surface includes documentation, support, engineering blog, and 17 more developer resources.'
plans:
- name: Bikky Plans Pricing
  plan_count: 0
  slug: bikky-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Bikky Rate Limits
  slug: bikky-rate-limits
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 23.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.17
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bikky/bikky-2026-06-20T173237.png
security:
- kind: domain-security
  name: Bikky Domain Security
  slug: bikky-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bikky Trust Center
  slug: bikky-trust-center
  summary_line: SOC 2
slug: bikky
tags:
- Restaurant
- Customer Data Platform
- Guest Analytics
- Integration
- Marketing
- Loyalty
website: https://bikky.com/
---
