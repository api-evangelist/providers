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
- description: API for Carver Edison providing data integration and device control for renewable energy management.
  name: Carver Edison API
  slug: carver-edison-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/carver-edison/llms/carver-edison-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carver-edison-llms.txt
- group: other
  href: https://artifacts.apis.io/carver-edison/hosts/carver-edison-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carver-edison-hosts.yml
- group: other
  href: https://artifacts.apis.io/carver-edison/vendors/carver-edison-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carver-edison-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://carveredison.com/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carveredison
- group: auth
  href: https://artifacts.apis.io/carver-edison/security/carver-edison-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carver-edison-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carveredison.com/
- group: docs
  title: ''
  type: Documentation
  url: https://carveredison.com/platform/
- group: company
  title: ''
  type: Blog
  url: https://carveredison.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carveredison.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carveredison.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/carver-edison/terms/carver-edison-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carver-edison-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carver-edison/privacy/carver-edison-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carver-edison-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carver-edison/eligibility/carver-edison-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carver-edison-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carver-edison/ai-preferences/carver-edison-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carver-edison-ai-preferences.yml
coverage:
  checked: '2026-10-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at the API host.
  evidence:
  - status: 0
    url: https://api.carveredison.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Carver Edison is a technology company focused on innovative solutions in the energy sector. The firm develops advanced hardware and software platforms for renewable energy management, offering APIs for data integration, device control, and analytics. While detailed public information is limited, the company positions itself as a partner for enterprises seeking to modernize energy infrastructure and improve operational efficiency. Carver Edison provides tools to reduce stock‑based compensation expense, minimize dilution, and enhance earnings per share for finance teams, while also delivering employee equity participation solutions for HR and total‑rewards groups. Its platform integrates with existing ERP and payroll systems, delivering real‑time insights and automated workflows for equity plan administration.
image: https://carveredison.com/assets/og/home-card.png
layout: provider
modified: '2026-10-07'
name: Carver Edison
nav: Providers
network: true
overview: 'Carver Edison is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Equity, Software-as-a-Service, Platform, and Stock-Compensation.


  Carver Edison''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 14.9
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/carver-edison/carver-edison-2026-11-03T123429.png
security:
- kind: domain-security
  name: Carver Edison Domain Security
  slug: carver-edison-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carver-edison
tags:
- Finance
- Equity
- Software-as-a-Service
- Platform
- Stock-Compensation
website: https://carveredison.com/
---
