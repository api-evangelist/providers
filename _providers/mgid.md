---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API for advertisers and agencies to manage campaigns, teasers, targeting, conversion tracking, and access detailed statistics and reporting for native advertising campaigns.
  name: MGID Advertiser API
  slug: mgid-advertiser-api
- description: REST API for publishers to retrieve widget and website performance metrics including impressions, clicks, revenue, CPM, eCPM, visibility rates, and traffic analytics broken down by date, device, count
  name: MGID Publisher API
  slug: mgid-publisher-api
- description: REST API for advertising agencies to manage client accounts, retrieve financial statistics, view expense reports by service type, and transfer funds between agency and client accounts.
  name: MGID Agency API
  slug: mgid-agency-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/mgid/security/mgid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mgid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mgid.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.mgid.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mgid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mgid-inc-
- group: company
  title: ''
  type: Blog
  url: https://www.mgid.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://help.mgid.com/mgids-pricing-and-billing-model
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mgid.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/MGID
- group: commercial
  href: https://artifacts.apis.io/mgid/plans/mgid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mgid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mgid/rate-limits/mgid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mgid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mgid/finops/mgid-finops.yml
  title: ''
  type: FinOps
  url: finops/mgid-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://help.mgid.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.mgid.com/advertisers/get-started-with-mgid-ads
- group: operate
  title: ''
  type: Support
  url: https://www.mgid.com/contacts
- group: operate
  title: ''
  type: FAQ
  url: https://help.mgid.com/advertisers/faq
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.mgid.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.mgid.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mgid.com/services/advertisers-tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mgid.com/services/privacy-policy
- group: auth
  href: https://artifacts.apis.io/mgid/authentication/mgid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mgid-authentication.yml
- group: design
  href: https://artifacts.apis.io/mgid/conventions/mgid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mgid-conventions.yml
- group: design
  href: https://artifacts.apis.io/mgid/errors/mgid-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mgid-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mgid/lifecycle/mgid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mgid-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/mgid/packages/mgid-packages.yml
  title: ''
  type: Packages
  url: packages/mgid-packages.yml
- group: design
  href: https://artifacts.apis.io/mgid/components/mgid-components.yml
  title: ''
  type: Components
  url: components/mgid-components.yml
- group: design
  href: https://artifacts.apis.io/mgid/conformance/mgid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mgid-conformance.yml
- group: design
  href: https://artifacts.apis.io/mgid/data-model/mgid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mgid-data-model.yml
- group: agent
  href: https://artifacts.apis.io/mgid/llms/mgid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mgid-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mgid/terms/mgid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mgid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mgid/privacy/mgid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mgid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mgid/eligibility/mgid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mgid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mgid/ai-preferences/mgid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mgid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mgid/data-license/mgid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mgid-data-license.yml
created: '2026-06-13'
description: MGID is a native advertising platform providing a REST API for managing publishers, advertisers, and agencies. The API enables management of campaigns, ad teasers, widgets, conversion tracking, geo and device targeting, and access to detailed traffic and revenue analytics for content monetization across native, display, and video ad formats.
finops:
- has_sources: false
  method: generated
  name: MGID Finops
  primary_unit: ''
  service_category: ''
  slug: mgid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mgid.png
jsonld:
- class_count: 23
  name: Mgid Context
  property_count: 0
  slug: mgid-context
layout: provider
modified: '2026-08-12'
name: MGID
nav: Providers
network: true
overview: 'MGID is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Native Advertising, AdTech, Publishers, Advertisers, and Campaigns.


  The MGID catalog on APIs.io includes 1 JSON-LD context.


  MGID''s developer surface includes documentation, engineering blog, pricing, API reference, getting-started guide, support, FAQ, and 27 more developer resources.'
plans:
- name: MGID Plans Pricing
  plan_count: 3
  slug: mgid-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 4
  name: MGID Rate Limits
  slug: mgid-rate-limits
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 37.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.68
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.0
    catalog_earned_first_party: 24.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 12.7
    developer_ergonomics: 39.5
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 36.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mgid/mgid-2026-06-20T185319.png
security:
- kind: authentication
  name: MGID Authentication
  slug: mgid-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MGID Domain Security
  slug: mgid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mgid
tags:
- Native Advertising
- AdTech
- Publishers
- Advertisers
- Campaigns
- Content Monetization
- Programmatic
website: https://www.mgid.com
---
