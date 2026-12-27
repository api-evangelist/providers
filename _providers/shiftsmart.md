---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The private REST API backing the Shiftsmart worker and manager applications. Probing confirms a live FeathersJS service at api.shiftsmart.com: an unauthenticated GET /health returns 200, service colle'
  name: Shiftsmart Platform API
  slug: shiftsmart-platform-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://shiftsmart.com/
- group: company
  title: ''
  type: Blog
  url: https://shiftsmart.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.shiftsmart.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shiftsmartinc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shiftsmart.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shiftsmart.com/employer-terms-of-service
- group: commercial
  title: ''
  type: PartnerTermsOfService
  url: https://shiftsmart.com/partner-terms-of-service
- group: company
  title: ''
  type: News
  url: https://shiftsmart.com/news
- group: company
  title: ''
  type: Careers
  url: https://shiftsmart.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://shiftsmart.com/contact
- group: build
  href: https://artifacts.apis.io/shiftsmart/packages/shiftsmart-packages.yml
  title: ''
  type: Packages
  url: packages/shiftsmart-packages.yml
- group: agent
  href: https://artifacts.apis.io/shiftsmart/llms/shiftsmart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shiftsmart-llms.txt
- group: design
  href: https://artifacts.apis.io/shiftsmart/conformance/shiftsmart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shiftsmart-conformance.yml
- group: auth
  href: https://artifacts.apis.io/shiftsmart/security/shiftsmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiftsmart-domain-security.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/shiftsmart_stock/
- group: commercial
  href: https://artifacts.apis.io/shiftsmart/terms/shiftsmart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shiftsmart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shiftsmart/privacy/shiftsmart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shiftsmart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shiftsmart/eligibility/shiftsmart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shiftsmart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shiftsmart/ai-preferences/shiftsmart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shiftsmart-ai-preferences.yml
created: '2026-08-02'
description: Shiftsmart is a workforce management and flexible-labor platform that connects enterprises and government agencies with a community of independent workers across more than 50 countries. The platform covers the full labor lifecycle — sourcing workers from profiles carrying credentials and performance metrics, onboarding and training them into custom labor pools, building optimized schedules from rules and templates, dispatching shifts by in-app notification or SMS, tracking GPS-verified attendance and productivity, and paying workers within 24 hours via real-time debit transfers and payroll integrations. Shiftsmart also runs location-level audits, mystery shopping and compliance programs on top of the same labor network. The platform is delivered through worker and manager mobile applications backed by a private REST API at api.shiftsmart.com; Shiftsmart publishes no public developer portal, API reference, or machine-readable specification.
image: https://cdn.prod.website-files.com/602a3f3e454f14956d14543a/6660192ccef2360b51721359_Shiftsmart%20Webclip.png
layout: provider
modified: '2026-08-02'
name: Shiftsmart
nav: Providers
network: true
overview: 'Shiftsmart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workforce Management, Staffing, Scheduling, and Labor Marketplace.


  Shiftsmart''s developer surface includes engineering blog, support, product news, and 16 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 18.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 18.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shiftsmart/shiftsmart-2026-09-02T155203.png
security:
- kind: authentication
  name: Shiftsmart Authentication
  slug: shiftsmart-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shiftsmart Domain Security
  slug: shiftsmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shiftsmart
tags:
- Company
- Workforce Management
- Staffing
- Scheduling
- Labor Marketplace
- Human Resources
- Gig Economy
- Workforce
- Payments
- Field Service Management
website: https://shiftsmart.com/
---
