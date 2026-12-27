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
api_count: 1
apis:
- description: REST API for AppFolio Property Manager data.
  name: Skywalk API
  slug: skywalk-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/skywalkapi-com/conformance/skywalkapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skywalkapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skywalkapi-com/llms/skywalkapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skywalkapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/skywalkapi-com/hosts/skywalkapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skywalkapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skywalkapi-com/vendors/skywalkapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skywalkapi-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skywalkapi-com/security/skywalkapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skywalkapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skywalkapi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://skywalkapi.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://skywalkapi.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://skywalkapi.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://skywalkapi.com/docs/api/guides/get-an-api-key
- group: operate
  title: ''
  type: Support
  url: https://skywalkapi.com/docs/support
- group: company
  title: ''
  type: Blog
  url: https://skywalkapi.com/docs/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://skywalkapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skywalkapi.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skywalkapi.com/legal/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://skywalkapi.com/docs/api/guides/openapi-postman
- group: commercial
  href: https://artifacts.apis.io/skywalkapi-com/terms/skywalkapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skywalkapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skywalkapi-com/privacy/skywalkapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skywalkapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skywalkapi-com/eligibility/skywalkapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skywalkapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/skywalkapi-com/ai-preferences/skywalkapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/skywalkapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/skywalkapi-com/data-license/skywalkapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skywalkapi-com-data-license.yml
created: '2026-10-31'
description: Skywalk API provides a JSON REST API enabling integration with AppFolio® Property Manager. It offers over forty endpoints for reading and writing property management data, supports OAuth for platforms, and includes AI agent MCP capabilities. The service targets developers, teams, and executives seeking automated data access and AI-driven workflows, with consulting and custom integration options.
image: https://skywalkapi.com/assets/og/index.jpg
layout: provider
modified: '2026-10-31'
name: skywalkapi-com
nav: Providers
network: true
overview: 'skywalkapi-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Integration, and Artificial Intelligence.


  skywalkapi-com''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 24.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skywalkapi-com/skywalkapi-com-2026-11-03T143321.png
security:
- kind: domain-security
  name: skywalkapi-com Domain Security
  slug: skywalkapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skywalkapi-com
tags:
- Company
- PropTech
- Integration
- Artificial Intelligence
website: https://skywalkapi.com/
---
