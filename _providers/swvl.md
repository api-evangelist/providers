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
- description: Swvl provides on‑demand bus transportation APIs accessible via their developer portal.
  name: Swvl API
  slug: swvl-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/swvl/llms/swvl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swvl-llms.txt
- group: other
  href: https://artifacts.apis.io/swvl/hosts/swvl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swvl-hosts.yml
- group: other
  href: https://artifacts.apis.io/swvl/vendors/swvl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swvl-vendors.yml
- group: build
  href: https://artifacts.apis.io/swvl/packages/swvl-packages.yml
  title: ''
  type: SDKs
  url: packages/swvl-packages.yml
- group: build
  href: https://artifacts.apis.io/swvl/packages/swvl-packages.yml
  title: ''
  type: Packages
  url: packages/swvl-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swvl.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swvl.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.swvl.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swvl
- group: auth
  href: https://artifacts.apis.io/swvl/security/swvl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swvl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swvl.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.swvl.com/partner-portal
- group: start
  title: ''
  type: GettingStarted
  url: https://www.swvl.com/request-demo
- group: company
  title: ''
  type: Blog
  url: https://www.swvl.com/blog
- group: commercial
  href: https://artifacts.apis.io/swvl/terms/swvl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swvl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swvl/privacy/swvl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swvl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swvl/eligibility/swvl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swvl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/swvl/ai-preferences/swvl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/swvl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/swvl/data-license/swvl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swvl-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Swvl's developer portal and API reference pages provide only HTML docs with no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files discovered.
  evidence:
  - status: 0
    url: https://api.swvl.com/openapi.json
  - status: 0
    url: https://api.swvl.com/openapi.yaml
  - status: 0
    url: https://api.swvl.com/swagger.json
  - status: 0
    url: https://api.swvl.com/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Swvl provides on‑demand bus transportation solutions for commuters, students, and enterprises across multiple countries. The platform offers a rider app for booking and tracking rides, a partner portal for fleet operators, and an admin dashboard for managing operations. Swvl’s services include Mobility‑as‑a‑Service, software solutions for fleet dispatch, and customizable transit options for businesses, schools, and events.
image: https://cdn.prod.website-files.com/6874bcb26cc8479274177d70/68a8a269b7ef7da9ace5c93c_Media_kit-3.png
layout: provider
modified: '2026-10-13'
name: Swvl
nav: Providers
network: true
overview: 'Swvl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mobility, Transportation, On-Demand, Fleet Management, and B2B Solutions.


  Swvl''s developer surface includes getting-started guide, engineering blog, and 17 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 18.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swvl/swvl-2026-11-03T144216.png
security:
- kind: domain-security
  name: Swvl Domain Security
  slug: swvl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: swvl
tags:
- Mobility
- Transportation
- On-Demand
- Fleet Management
- B2B Solutions
website: https://www.swvl.com
---
