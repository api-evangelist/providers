---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/carrd/security/carrd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carrd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carrd.co/
- group: docs
  title: ''
  type: Documentation
  url: https://carrd.co/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://carrd.co/docs/building/basics
- group: operate
  title: ''
  type: Support
  url: https://carrd.co/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://carrd.co/pro
- group: start
  title: ''
  type: SignUp
  url: https://carrd.co/signup
- group: start
  title: ''
  type: Login
  url: https://carrd.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carrd.co/docs/general/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carrd.co/docs/general/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://carrd.co/docs/general/changelog
- group: operate
  href: https://artifacts.apis.io/carrd/changelog/carrd-changelog.yml
  title: Carrd changelog (captured)
  type: ChangeLog
  url: changelog/carrd-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/carrd/plans/carrd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carrd-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/carrd/integrations/_index.yml
  title: Outbound integration graph (Carrd as API client)
  type: Integrations
  url: integrations/_index.yml
- group: agent
  href: https://artifacts.apis.io/carrd/llms/carrd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carrd-llms.txt
- group: commercial
  href: https://artifacts.apis.io/carrd/terms/carrd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carrd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carrd/privacy/carrd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carrd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carrd/eligibility/carrd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carrd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carrd/ai-preferences/carrd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carrd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carrd/data-license/carrd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carrd-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: 'Carrd is a consumer/creator one-page site builder with no developer program at all: carrd.co/api, /docs/api and /developers all return a hard 404, the documentation index has six sections (General, Sites, Building, Forms, Account, Pro) and not one of them mentions an API, and the only HTTP surface documented is outbound — Pro-tier forms posting submissions into partner APIs or to a URL the site owner supplies.'
  evidence:
  - status: 404
    url: https://carrd.co/developers
  - status: 404
    url: https://carrd.co/docs/api
  - status: 404
    url: https://carrd.co/openapi.json
  - status: 404
    url: https://carrd.co/.well-known/agent-card.json
  - status: 200
    url: https://carrd.co/docs
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: Carrd is a hosted no-code website builder for simple, fully responsive one-page sites — personal profiles, landing pages, portfolios, link pages and small campaign sites. Started as a side project by AJ (@ajlkn) and now operated by Carrd Inc., it offers a free tier of three sites and sixteen paid annual Pro tiers banded Lite, Standard and Plus, topping out at 1,000 sites. Carrd publishes no public API, no developer portal, no SDKs and no machine-readable specification; its only HTTP integration surface points outward, with Pro-tier form elements delivering submissions into twenty email/CRM platforms, Zapier, Make, n8n and Airtable, or to a URL the site owner supplies. Carrd is best understood as an API consumer rather than an API provider.
image: https://carrd.co/assets/docs/images/brand/png/logo-color-light.png
layout: provider
modified: '2026-08-12'
name: Carrd
nav: Providers
network: true
overview: 'Carrd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Website Builder, No-Code, Landing Pages, and Web Hosting.


  Carrd''s developer surface includes documentation, getting-started guide, support, pricing, signup flow, changelog, and 14 more developer resources.'
plans:
- name: Carrd Plans Pricing
  plan_count: 17
  slug: carrd-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 27.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.29
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 26.3
  provenance: null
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
screenshot: https://apis.io/screenshots/carrd/carrd-2026-09-02T145017.png
security:
- kind: domain-security
  name: Carrd Domain Security
  slug: carrd-domain-security
  summary_line: TLSv1.3 · DMARC
slug: carrd
tags:
- Company
- Website Builder
- No-Code
- Landing Pages
- Web Hosting
- Site Builder
- Forms
- Software-as-a-Service
website: https://carrd.co/
---
