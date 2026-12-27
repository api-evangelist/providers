---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
  score: 10.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/tweekit-io/mcp/tweekit-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/tweekit-io-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/tweekit-io/plans/tweekit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tweekit-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/tweekit-io/authentication/tweekit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tweekit-io-authentication.yml
- group: other
  href: https://artifacts.apis.io/tweekit-io/hosts/tweekit-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tweekit-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tweekit-io/vendors/tweekit-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tweekit-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/tweekit-io/packages/tweekit-io-packages.yml
  title: ''
  type: SDKs
  url: packages/tweekit-io-packages.yml
- group: build
  href: https://artifacts.apis.io/tweekit-io/packages/tweekit-io-packages.yml
  title: ''
  type: Packages
  url: packages/tweekit-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/tweekit-io/security/tweekit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tweekit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tweekit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tweekit.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tweekit.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tweekit.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tweekit.io/privacy
- group: commercial
  href: https://artifacts.apis.io/tweekit-io/terms/tweekit-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tweekit-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tweekit-io/eligibility/tweekit-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tweekit-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tweekit-io/data-license/tweekit-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tweekit-io-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://tweekit.io/docs/rest-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: TweekIT provides a universal file translation service for AI workflows, offering fast, stateless APIs that convert any media type into optimized assets. The platform includes REST and Widget APIs, detailed documentation, pricing plans, and a managed MCP server for seamless integration into AI pipelines.
image: https://tweekit.io/images/seo_logo.png
layout: provider
modified: '2026-10-30'
name: tweekit-io
nav: Providers
network: true
overview: 'tweekit-io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, File Conversion, and Media.


  tweekit-io''s developer surface includes authentication, documentation, pricing, and 13 more developer resources.'
plans:
- name: tweekit-io Plans Pricing
  plan_count: 5
  slug: tweekit-io-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 20.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.62
  coverage:
    artifact_dirs: 14
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 43.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tweekit-io/tweekit-io-2026-11-03T145304.png
security:
- kind: authentication
  name: tweekit-io Authentication
  slug: tweekit-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: tweekit-io Domain Security
  slug: tweekit-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tweekit-io
tags:
- Company
- Artificial Intelligence
- File Conversion
- Media
website: https://tweekit.io/
---
