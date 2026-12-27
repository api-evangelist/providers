---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Localazy Agentic Access
  operation_count: 7
  slug: localazy-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.localazy.com
  baseurl_source: declared
  description: Download translated files for a specific language.
  name: Localazy Export API
  slug: localazy-export-api
- baseURL: https://api.localazy.com
  baseurl_source: declared
  description: List files and read file content as keys and translations.
  name: Localazy Files API
  slug: localazy-files-api
- baseURL: https://api.localazy.com
  baseurl_source: declared
  description: Import and upload source and translation content.
  name: Localazy Import API
  slug: localazy-import-api
- baseURL: https://api.localazy.com
  baseurl_source: declared
  description: List and create projects, and read project languages.
  name: Localazy Projects API
  slug: localazy-projects-api
artifact_total: 16
collections:
- collection_type: open
  name: Localazy Export API
  slug: open-localazy-export-api
- collection_type: open
  name: Localazy Export Files API
  slug: open-localazy-files-api
- collection_type: open
  name: Localazy Export Import API
  slug: open-localazy-import-api
- collection_type: open
  name: Localazy Export Projects API
  slug: open-localazy-projects-api
- collection_type: open
  name: Localazy API
  slug: open-localazy
common:
- group: agent
  href: https://artifacts.apis.io/localazy/agentic-access/localazy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/localazy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/localazy/security/localazy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localazy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/localazy/authentication/localazy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/localazy-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/localazy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/localazy
- group: company
  title: ''
  type: Website
  url: https://localazy.com
- group: docs
  title: ''
  type: Documentation
  url: https://localazy.com/docs/api/introduction
- group: commercial
  href: https://artifacts.apis.io/localazy/plans/localazy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localazy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/localazy/rate-limits/localazy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/localazy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/localazy/finops/localazy-finops.yml
  title: ''
  type: FinOps
  url: finops/localazy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://localazy.com/blog
created: '2026-06-21'
description: Localazy is a localization and translation management platform built for developers. Its REST API at https://api.localazy.com lets teams import and upload source content, export and download translated files, list and manage files, languages, and projects, and drive AI-assisted translation - all authenticated with project, translation, or organization tokens.
finops:
- has_sources: true
  method: generated
  name: Localazy Finops
  primary_unit: ''
  service_category: Localization and Translation
  slug: localazy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/localazy.png
layout: provider
modified: '2026-06-21'
name: Localazy
nav: Providers
network: true
overview: 'Localazy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Export API, Files API, Import API, and 1 more. Tagged areas include Localization, Translation, Internationalization, i18n, and L10n.


  The Localazy catalog on APIs.io includes 1 Spectral governance ruleset.


  Localazy''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Localazy Plans Pricing
  plan_count: 5
  slug: localazy-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Localazy Rate Limits
  slug: localazy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Localazy API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 1
  slug: localazy-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.2
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/localazy/localazy-2026-07-25T225430.png
security:
- kind: authentication
  name: Localazy Authentication
  slug: localazy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Localazy Domain Security
  slug: localazy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: localazy
tags:
- Localization
- Translation
- Internationalization
- i18n
- L10n
- Translation Management
website: https://localazy.com
---
