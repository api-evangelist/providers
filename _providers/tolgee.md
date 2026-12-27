---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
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
    pagination_ratio: na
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Tolgee Agentic Access
  operation_count: 25
  slug: tolgee-agentic-access
  summary_line: 25 operations · 16 acting
api_count: 1
apis:
- baseURL: https://app.tolgee.io
  baseurl_source: declared
  description: Inspect the current API key.
  name: Tolgee API Keys API
  slug: tolgee-api-keys-api
- baseURL: https://app.tolgee.io
  baseurl_source: declared
  description: Export localization files and import translation data.
  name: Tolgee Import/Export API
  slug: tolgee-import-export-api
- baseURL: https://app.tolgee.io
  baseurl_source: declared
  description: Manage translation keys within a project.
  name: Tolgee Keys API
  slug: tolgee-keys-api
- baseURL: https://app.tolgee.io
  baseurl_source: declared
  description: Manage project languages (locales).
  name: Tolgee Languages API
  slug: tolgee-languages-api
- baseURL: https://app.tolgee.io
  baseurl_source: declared
  description: Create and manage localization projects.
  name: Tolgee Projects API
  slug: tolgee-projects-api
- baseURL: https://app.tolgee.io
  baseurl_source: declared
  description: Attach visual context screenshots to keys.
  name: Tolgee Screenshots API
  slug: tolgee-screenshots-api
- baseURL: https://app.tolgee.io
  baseurl_source: declared
  description: Read and write translations and their states.
  name: Tolgee Translations API
  slug: tolgee-translations-api
artifact_total: 22
collections:
- collection_type: open
  name: Tolgee API Keys API
  slug: open-tolgee-api-keys-api
- collection_type: open
  name: Tolgee API Keys Import/Export API
  slug: open-tolgee-import-export-api
- collection_type: open
  name: Tolgee API Keys API
  slug: open-tolgee-keys-api
- collection_type: open
  name: Tolgee API Keys Languages API
  slug: open-tolgee-languages-api
- collection_type: open
  name: Tolgee API Keys Projects API
  slug: open-tolgee-projects-api
- collection_type: open
  name: Tolgee API Keys Screenshots API
  slug: open-tolgee-screenshots-api
- collection_type: open
  name: Tolgee API Keys Translations API
  slug: open-tolgee-translations-api
- collection_type: open
  name: Tolgee API
  slug: open-tolgee
common:
- group: agent
  href: https://artifacts.apis.io/tolgee/agentic-access/tolgee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tolgee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tolgee/security/tolgee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tolgee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tolgee/authentication/tolgee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tolgee-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tolgee
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tolgee
- group: company
  title: ''
  type: Website
  url: https://tolgee.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tolgee.io
- group: commercial
  href: https://artifacts.apis.io/tolgee/plans/tolgee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tolgee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tolgee/rate-limits/tolgee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tolgee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tolgee/finops/tolgee-finops.yml
  title: ''
  type: FinOps
  url: finops/tolgee-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://tolgee.io/blog
created: '2026-06-21'
description: Tolgee is an open-source localization platform for translating web and mobile applications. It provides in-context translation, AI-assisted machine translation, framework SDKs, a CLI, and a REST API. Teams can self-host the open-source platform for free via Docker or use Tolgee Cloud (app.tolgee.io). The REST API exposes projects, localization keys, translations, languages, import/export, and screenshots, authenticated with a project API key sent in the X-API-Key header.
finops:
- has_sources: true
  method: generated
  name: Tolgee Finops
  primary_unit: ''
  service_category: Developer Tools and Localization
  slug: tolgee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tolgee.png
layout: provider
modified: '2026-09-16'
name: Tolgee
nav: Providers
network: true
overview: 'Tolgee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including API Keys API, Import/Export API, Keys API, and 4 more. Tagged areas include Localization, i18n, Translation, Open Source, and Developer Tools.


  The Tolgee catalog on APIs.io includes 1 Spectral governance ruleset.


  Tolgee''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Tolgee Plans Pricing
  plan_count: 6
  slug: tolgee-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: Tolgee Rate Limits
  slug: tolgee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Tolgee API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: tolgee-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 31.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.71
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
    contract_quality: 53.9
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/tolgee/tolgee-2026-09-02T163851.png
security:
- kind: authentication
  name: Tolgee Authentication
  slug: tolgee-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tolgee Domain Security
  slug: tolgee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tolgee
tags:
- Localization
- i18n
- Translation
- Open Source
- Developer Tools
- Internationalization
website: https://tolgee.io
---
