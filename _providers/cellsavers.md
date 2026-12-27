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
- description: API documentation hosted at api-docs.puls.com, but no machine-readable spec was found.
  name: Cellsavers API
  slug: cellsavers-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cellsavers/vendors/cellsavers-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cellsavers-vendors.yml
- group: agent
  href: https://artifacts.apis.io/cellsavers/llms/cellsavers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cellsavers-llms.txt
- group: other
  href: https://artifacts.apis.io/cellsavers/hosts/cellsavers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cellsavers-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://puls.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://puls.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://puls.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://puls.com/press
- group: start
  title: ''
  type: Login
  url: https://puls.com/re/login
- group: company
  title: ''
  type: Blog
  url: https://blog.puls.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.puls.com/
- group: auth
  href: https://artifacts.apis.io/cellsavers/security/cellsavers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellsavers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://puls.com
- group: commercial
  href: https://artifacts.apis.io/cellsavers/terms/cellsavers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cellsavers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cellsavers/eligibility/cellsavers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cellsavers-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cellsavers/ai-preferences/cellsavers-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cellsavers-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cellsavers/data-license/cellsavers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cellsavers-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: API docs at https://api-docs.puls.com/ provide no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract.
  evidence:
  - status: 200
    url: https://api-docs.puls.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Cellsavers provides home care and repair services, offering TV mounting, appliance repair, handyman services, iPhone repair, smart home installation, garage door repair, and plumbing. The company serves millions of households, emphasizing vetted technicians and a comprehensive service platform.
image: https://d7gh5vrfihrl.cloudfront.net/website/banners/home-page/1200.png
layout: provider
modified: '2026-10-07'
name: Cellsavers
nav: Providers
network: true
overview: 'Cellsavers is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Care, Repair, Handyman, and Smart Home.


  Cellsavers'' developer surface includes pricing, engineering blog, documentation, and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 17.5
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/cellsavers/cellsavers-2026-11-03T123626.png
security:
- kind: domain-security
  name: Cellsavers Domain Security
  slug: cellsavers-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cellsavers
tags:
- Company
- Home Care
- Repair
- Handyman
- Smart Home
- Services
website: https://puls.com
---
