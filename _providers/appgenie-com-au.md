---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for AppGenie's Compliance MCP platform, documented at the developer portal.
  name: Compliance MCP API
  slug: compliance-mcp-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/appgenie-com-au/authentication/appgenie-com-au-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appgenie-com-au-authentication.yml
- group: other
  href: https://artifacts.apis.io/appgenie-com-au/hosts/appgenie-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appgenie-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/appgenie-com-au/vendors/appgenie-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appgenie-com-au-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://appgenie.com.au/compliance-mcp/releases
- group: auth
  href: https://artifacts.apis.io/appgenie-com-au/security/appgenie-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appgenie-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appgenie.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://appgenie.com.au/developer_services
- group: docs
  title: ''
  type: Documentation
  url: https://appgenie.com.au/compliance-mcp/docs
- group: company
  title: ''
  type: Blog
  url: https://appgenie.com.au/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appgenie.com.au/Legal/Terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appgenie.com.au/Legal/Privacy
- group: commercial
  href: https://artifacts.apis.io/appgenie-com-au/terms/appgenie-com-au-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appgenie-com-au-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appgenie-com-au/privacy/appgenie-com-au-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appgenie-com-au-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appgenie-com-au/eligibility/appgenie-com-au-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appgenie-com-au-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/appgenie-com-au/ai-preferences/appgenie-com-au-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/appgenie-com-au-ai-preferences.yml
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://appgenie.com.au/compliance-mcp/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AppGenie is a distinguished B2B-oriented IT service provider specializing in Salesforce, AWS, Azure and DevSecOps solutions. They help businesses transition to cloud platforms, optimise applications, and deliver custom software, consulting and staffing across Australia, New Zealand and India. Over 20 years of experience underpin their Salesforce ISV and consulting partnership, offering integration, migration and managed services.
image: https://appgenie.com.au/img/social/og-default.jpg
layout: provider
modified: '2026-11-01'
name: AppGenie
nav: Providers
network: true
overview: 'AppGenie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Cloud, Salesforce, DevSecOps, and Consulting.


  AppGenie''s developer surface includes authentication, changelog, documentation, engineering blog, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 20.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.23
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 14.3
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
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appgenie-com-au/appgenie-com-au-2026-12-08T192514.png
security:
- kind: authentication
  name: AppGenie Authentication
  slug: appgenie-com-au-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: AppGenie Domain Security
  slug: appgenie-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: appgenie-com-au
tags:
- B2B
- Cloud
- Salesforce
- DevSecOps
- Consulting
website: https://appgenie.com.au/
---
