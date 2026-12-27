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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The WeWork Partner API exposes the company''s global workspace inventory to integrators so that Supply Partners (third-party operators contributing spaces to WeWork) and Demand Partners (resellers and '
  name: WeWork Partner API
  slug: partner-api
- description: WeWork Workplace is the company's SaaS workplace-management platform sold to enterprises and landlords to manage flexible-office space across owned, leased, and partner locations. The product is refer
  name: WeWork Workplace
  provenance: unpublished
  slug: workplace
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.wework.com/newsroom
- group: company
  title: ''
  type: Website
  url: https://wework.com
- group: auth
  href: https://artifacts.apis.io/wework/security/wework-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wework-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.wework.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.wework.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.wework.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.wework.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.wework.com/docs/quick-start
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developers.wework.com/docs/release-notes
- group: auth
  title: ''
  type: Authentication
  url: https://developers.wework.com/how-to-guides/how-to-create-service-tokens
- group: start
  title: ''
  type: Signup
  url: https://developers.wework.com/quick-start/request-access/submit-app-for-review
- group: company
  title: ''
  type: Partners
  url: https://www.wework.com/info/partner-with-us
- group: start
  title: ''
  type: Login
  url: https://members.wework.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.wework.com
- group: company
  title: ''
  type: Newsroom
  url: https://newsroom.wework.com
- group: operate
  title: ''
  type: Contact
  url: https://www.wework.com/contact-us
- group: commercial
  title: ''
  type: Privacy
  url: https://www.wework.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wework.com/legal/terms-of-service
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.wework.com/legal/cookie-policy
- group: other
  title: ''
  type: Accessibility
  url: https://www.wework.com/legal/accessibility
- group: company
  title: ''
  type: Careers
  url: https://careers.wework.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wework
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wework
- group: commercial
  href: https://artifacts.apis.io/wework/terms/wework-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wework-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wework/privacy/wework-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wework-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wework/eligibility/wework-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wework-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wework/data-license/wework-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wework-data-license.yml
created: '2026-05-23'
description: WeWork is a global flexible-workspace provider operating ~600 owned locations plus a Coworking Partner Network of 2,000+ partner spaces across 20+ countries. The company filed for Chapter 11 bankruptcy on November 6, 2023 and emerged on May 30, 2024 as a private company majority-owned by real estate technology vendor Yardi Systems. WeWork exposes a Partner API ("Partner API will help bring WeWork space bookings to your apps and websites") for Supply and Demand partners covering identity, locations, inventory, availability/calendaring, booking, and keycard access, but the full API reference sits behind Auth0 authentication and is not publicly catalogable. No public OpenAPI, AsyncAPI, SDKs, CLIs, status page, RSS feed, or rate-limit documentation could be located.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wework.png
layout: provider
modified: '2026-10-06'
name: WeWork
nav: Providers
network: true
overview: 'WeWork is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Co-Working, Flexible Workspace, Real Estate, Workspace Booking, and Workplace Management.


  WeWork''s developer surface includes engineering blog, developer portal, documentation, API reference, getting-started guide, release notes, authentication, and 20 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 28.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 28.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wework/wework-2026-06-20T201418.png
security:
- kind: domain-security
  name: WeWork Domain Security
  slug: wework-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wework
tags:
- Co-Working
- Flexible Workspace
- Real Estate
- Workspace Booking
- Workplace Management
- Booking
- Inventory
website: https://wework.com
---
