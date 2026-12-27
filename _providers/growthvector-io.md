---
access_model:
  confidence: medium
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
  score: 10.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/growthvector-io/mcp/growthvector-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/growthvector-io-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/growthvector-io/plans/growthvector-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/growthvector-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/growthvector-io/llms/growthvector-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growthvector-io-llms.txt
- group: other
  href: https://artifacts.apis.io/growthvector-io/hosts/growthvector-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growthvector-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/growthvector-io/vendors/growthvector-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/growthvector-io-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://growthvector.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://growthvector.io/sem/execution
- group: auth
  href: https://artifacts.apis.io/growthvector-io/security/growthvector-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growthvector-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://growthvector.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://growthvector.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://growthvector.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://growthvector.io/privacy
- group: commercial
  href: https://artifacts.apis.io/growthvector-io/terms/growthvector-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/growthvector-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/growthvector-io/privacy/growthvector-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/growthvector-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/growthvector-io/eligibility/growthvector-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/growthvector-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/growthvector-io/data-license/growthvector-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/growthvector-io-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found after probing common spec URLs on growthvector.io, app.growthvector.io, and api.growthvector.io.
  evidence:
  - status: 200
    url: https://growthvector.io/guides
  - status: 404
    url: https://growthvector.io/openapi.json
  - status: 404
    url: https://app.growthvector.io/openapi.json
  - status: 404
    url: https://api.growthvector.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: GrowthVector.io provides practical guides and tools for SEO, GEO targeting, and growth marketing aimed at small businesses. Their offerings include an SEO audit tool, data extraction utilities, a WebP image converter, and detailed tutorials on paid ads, email, social, and affiliate marketing. The platform focuses on helping businesses improve organic search visibility, optimize ad spend, and leverage data-driven strategies for growth.
image: https://growthvector.io/logo.png
layout: provider
modified: '2026-10-30'
name: growthvector-io
nav: Providers
network: true
overview: 'growthvector-io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Growth Marketing, Data Extraction, and Small Business.


  growthvector-io''s developer surface includes documentation, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: growthvector-io Plans Pricing
  plan_count: 2
  slug: growthvector-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: growthvector-io Rate Limits
  slug: growthvector-io-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.58
  coverage:
    artifact_dirs: 27
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/growthvector-io/growthvector-io-2026-11-03T133105.png
security:
- kind: authentication
  name: growthvector-io Authentication
  slug: growthvector-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: growthvector-io Domain Security
  slug: growthvector-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: growthvector-io
tags:
- SEO
- Growth Marketing
- Data Extraction
- Small Business
website: https://growthvector.io/
---
