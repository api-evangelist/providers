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
- group: other
  href: https://artifacts.apis.io/taxid/hosts/taxid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taxid-hosts.yml
- group: other
  href: https://artifacts.apis.io/taxid/vendors/taxid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taxid-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taxid.pro/docs/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taxid.pro/docs/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://taxid.pro/pricing
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/
- group: start
  title: ''
  type: Login
  url: https://taxid.pro/login
- group: company
  title: ''
  type: Blog
  url: https://taxid.pro/blog
- group: auth
  href: https://artifacts.apis.io/taxid/security/taxid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taxid.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://taxid.pro/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://taxid.pro/docs/quick-check
- group: start
  title: ''
  type: GettingStarted
  url: https://taxid.pro/docs/quick-check
- group: operate
  title: ''
  type: Support
  url: https://taxid.pro/docs/mcp
- group: commercial
  href: https://artifacts.apis.io/taxid/terms/taxid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/taxid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/taxid/privacy/taxid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taxid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taxid/eligibility/taxid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/taxid-eligibility.yml
coverage:
  checked: '2026-10-21'
  detail: The provider's documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://taxid.pro/docs/quick-check
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: Tax ID Pro provides an API service that validates tax identification numbers for over 100 countries worldwide. It offers a simple REST endpoint and an MCP integration, enabling developers to quickly verify business and personal tax IDs in applications, supporting batch checks and CSV processing. The platform emphasizes ease of integration, comprehensive country coverage, and reliable validation for fintech, compliance, and SaaS solutions.
image: https://taxid.pro/tax-id-pro-card.png
layout: provider
modified: '2026-10-21'
name: Tax ID Pro
nav: Providers
network: true
overview: 'Tax ID Pro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, Validation, and Fintech.


  Tax ID Pro''s developer surface includes pricing, engineering blog, documentation, API reference, getting-started guide, support, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 21.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taxid/taxid-2026-11-03T144334.png
security:
- kind: domain-security
  name: Tax ID Pro Domain Security
  slug: taxid-domain-security
  summary_line: TLSv1.3 · HSTS
slug: taxid
tags:
- Company
- Tax
- Validation
- Fintech
website: https://taxid.pro/
---
