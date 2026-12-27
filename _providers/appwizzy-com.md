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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for AppWizzy platform as described in documentation.
  name: AppWizzy API
  slug: appwizzy-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/appwizzy-com/plans/appwizzy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appwizzy-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/appwizzy-com/changelog/appwizzy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appwizzy-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/appwizzy-com/llms/appwizzy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appwizzy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/appwizzy-com/well-known/appwizzy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appwizzy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/appwizzy-com/hosts/appwizzy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appwizzy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/appwizzy-com/vendors/appwizzy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appwizzy-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/appwizzy-com/security/appwizzy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appwizzy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appwizzy.com/
- group: company
  title: ''
  type: Blog
  url: https://appwizzy.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://appwizzy.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://appwizzy.com/documentation/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://appwizzy.com/documentation/github-integration
- group: start
  title: ''
  type: Login
  url: https://appwizzy.com/users/sign_in
- group: build
  title: ''
  type: Postman
  url: https://appwizzy.com/documentation/authorization-in-postman
- group: commercial
  title: ''
  type: Pricing
  url: https://appwizzy.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appwizzy.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appwizzy.com/terms
- group: commercial
  href: https://artifacts.apis.io/appwizzy-com/terms/appwizzy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appwizzy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appwizzy-com/privacy/appwizzy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appwizzy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appwizzy-com/eligibility/appwizzy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appwizzy-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/appwizzy-com/ai-preferences/appwizzy-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/appwizzy-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/appwizzy-com/data-license/appwizzy-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appwizzy-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://appwizzy.com/mcp
  - status: 200
    url: https://appwizzy.com/
  reason: partner-login
  state: gated
created: '2026-11-01'
description: AppWizzy provides a professional vibe‑coding platform that enables developers to build scalable web apps, SaaS, AI tools, and internal utilities with AI assistance. The platform offers templates, deployment guides, and integrations such as GitHub, aiming to simplify the creation and maintenance of modern applications for years to come.
image: https://appwizzy.com/assets/appwizzy-dashboard/appwizzy-og-6675faff5871466e034f58f230d7965fa8353b955b74352dfb3c9ea5e00b713b.png
layout: provider
modified: '2026-11-01'
name: AppWizzy
nav: Providers
network: true
overview: 'AppWizzy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Platform, Artificial Intelligence, Software-as-a-Service, Development, and Low-Code.


  AppWizzy''s developer surface includes changelog, engineering blog, documentation, getting-started guide, pricing, and 17 more developer resources.'
plans:
- name: AppWizzy Plans Pricing
  plan_count: 3
  slug: appwizzy-com-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 29.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.65
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appwizzy-com/appwizzy-com-2026-12-08T192633.png
security:
- kind: domain-security
  name: AppWizzy Domain Security
  slug: appwizzy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: appwizzy-com
tags:
- Platform
- Artificial Intelligence
- Software-as-a-Service
- Development
- Low-Code
website: https://appwizzy.com/
---
