---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://stage.abgapiservices.com
  baseurl_source: declared
  description: Car Availability API
  name: Avis Budget Group Car Availability API
  slug: avis-budget-car-availability-api
- baseURL: https://stage.abgapiservices.com
  baseurl_source: declared
  description: Keyword Search API
  name: Avis Budget Group Car Locations API
  slug: avis-budget-car-locations-api
- baseURL: https://stage.abgapiservices.com
  baseurl_source: declared
  description: Car Reservation API
  name: Avis Budget Group Car Reservation API
  slug: avis-budget-car-reservation-api
- baseURL: https://stage.abgapiservices.com
  baseurl_source: declared
  description: Terms and Conditions API
  name: Avis Budget Group Terms And Conditions API
  slug: avis-budget-terms-and-conditions-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/avis-budget/capabilities/avis-budget-capability-edges.yml
  title: Avis Budget Group Business Capability Map
  type: CapabilityMap
  url: capabilities/avis-budget-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/avis-budget/overlays/avis-budget-rental-cars-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avis-budget-rental-cars-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/avis-budget/skills/avis-budget-shop-and-book-a-rental-car.md
  title: ''
  type: AgentSkill
  url: skills/avis-budget-shop-and-book-a-rental-car.md
- group: agent
  href: https://artifacts.apis.io/avis-budget/skills/avis-budget-manage-a-reservation.md
  title: ''
  type: AgentSkill
  url: skills/avis-budget-manage-a-reservation.md
- group: company
  title: ''
  type: Website
  url: https://www.avisbudgetgroup.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.avis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.avis.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.avis.com/apis/rental-cars/versions/2fd66e15-44a2-4bc2-a96e-84b56a19c903
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.avis.com/getting-started
- group: docs
  title: API Design Guide
  type: Documentation
  url: https://developer.avis.com/guides
- group: operate
  title: ''
  type: Support
  url: https://developer.avis.com/support
- group: operate
  title: ''
  type: Contact
  url: https://developer.avis.com/contact-us
- group: operate
  title: Report a Bug
  type: IssueTracker
  url: https://developer.avis.com/report-bug
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.avis.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://developer.avis.com/register
- group: start
  title: ''
  type: Login
  url: https://developer.avis.com/login
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/1524765/SzKWudFC
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developer.avis.com/llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.avis.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avisbudgetgroup.com/home/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avisbudgetgroup.com/home/privacy-policy
- group: operate
  title: ''
  type: PressReleases
  url: https://www.avisbudgetgroup.com/home/news-and-media/press-release
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/avisbudgetgroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avis-budget-group/
- group: auth
  href: https://artifacts.apis.io/avis-budget/security/avis-budget-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avis-budget-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/avis-budget/well-known/avis-budget-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avis-budget-well-known.yml
- group: agent
  href: https://artifacts.apis.io/avis-budget/llms/avis-budget-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avis-budget-llms.txt
- group: agent
  href: https://artifacts.apis.io/avis-budget/llms/avis-budget-avis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avis-budget-avis-com-llms.txt
- group: design
  href: https://artifacts.apis.io/avis-budget/conformance/avis-budget-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avis-budget-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/avis-budget/plans/avis-budget-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avis-budget-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/avis-budget/components/avis-budget-components.yml
  title: ''
  type: Components
  url: components/avis-budget-components.yml
- group: start
  href: https://artifacts.apis.io/avis-budget/sandbox/avis-budget-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/avis-budget-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/avis-budget/rate-limits/avis-budget-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avis-budget-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/avis-budget/lifecycle/avis-budget-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/avis-budget-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avis-budget/lifecycle/avis-budget-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avis-budget-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/avis-budget/changelog/avis-budget-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/avis-budget-changelog.yml
- group: design
  href: https://artifacts.apis.io/avis-budget/conventions/avis-budget-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avis-budget-conventions.yml
- group: auth
  href: https://artifacts.apis.io/avis-budget/authentication/avis-budget-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avis-budget-authentication.yml
- group: auth
  href: https://artifacts.apis.io/avis-budget/scopes/avis-budget-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/avis-budget-scopes.yml
- group: agent
  href: https://artifacts.apis.io/avis-budget/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/avis-budget/terms/avis-budget-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avis-budget-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avis-budget/privacy/avis-budget-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avis-budget-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avis-budget/eligibility/avis-budget-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avis-budget-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avis-budget/ai-preferences/avis-budget-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avis-budget-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/avis-budget/data-license/avis-budget-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avis-budget-data-license.yml
created: '2026-01-01'
description: 'Avis Budget Group (NASDAQ: CAR) is a global provider of vehicle rental and mobility solutions operating the Avis, Budget, Budget Truck, Payless and Zipcar brands across roughly 11,000 rental locations in about 180 countries. The Avis Budget Group Developer Portal (developer.avis.com, a Kong-hosted portal) publishes the Rental Cars 2.0.0 REST API — location keyword search, vehicle availability and rate shopping, reservation create/view/modify/cancel, and location-specific terms and conditions — for travel, airline, OTA and partner applications, secured with OAuth 2.0 client credentials and gated behind partner sign-up and ABG approval. A white-label car rental booking solution is offered alongside the API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avis-budget.png
layout: provider
modified: '2026-09-18'
name: Avis Budget Group
nav: Providers
network: true
overview: 'Avis Budget Group publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Car Availability API, Car Locations API, Car Reservation API, and 1 more. Tagged areas include Fortune 500, Car Rental, Travel, Mobility, and Fleet Management.


  The Avis Budget Group catalog on APIs.io includes 1 Spectral governance ruleset.


  Avis Budget Group''s developer surface includes documentation, API reference, getting-started guide, support, changelog, signup flow, sandbox, and 38 more developer resources.'
plans:
- name: Avis Budget Group Plans Pricing
  plan_count: 0
  slug: avis-budget-plans-pricing
press:
- date: ''
  title: Cars & The Cloud
  url: https://ir.avisbudgetgroup.com/node/28796/pdf
- date: ''
  title: Avis Announces Google Home Integration with Artificial Intelligence ...
  url: https://avisbudgetgroup.gcs-web.com/news-releases/news-release-details/avis-announces-google-home-integration-artificial-intelligence
- date: ''
  title: Press Releases
  url: https://ir.avisbudgetgroup.com/press-releases?mobile=1&page=20
- date: ''
  title: Avis Budget Group Drives Forward Connected Car Innovation ...
  url: https://ir.powerfleet.com/press-releases/detail/295/avis-budget-group-drives-forward-connected-car-innovation
- date: ''
  title: Avis Budget Group's Strategy For AI, Innovation, And ...
  url: https://www.forbes.com/sites/peterhigh/2024/11/07/avis-budget-groups-strategy-for-ai-innovation-and-customer-focus/
random_paper: 35
rate_limits:
- limit_count: 0
  name: Avis Budget Group Rate Limits
  slug: avis-budget-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Avis Budget Group API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 6
  slug: avis-budget-rules
scopes:
- name: Avis Budget Group Scopes
  scope_count: 0
  slug: avis-budget-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.76
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 51.0
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 36.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/avis-budget/avis-budget-2026-07-25T201946.png
security:
- kind: authentication
  name: Avis Budget Group Authentication
  slug: avis-budget-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Avis Budget Group Domain Security
  slug: avis-budget-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: View, modify or cancel a reservation
  slug: avis-budget-manage-a-reservation
  url: https://artifacts.apis.io/avis-budget/skills/avis-budget-manage-a-reservation.md
- name: Shop and book a rental car
  slug: avis-budget-shop-and-book-a-rental-car
  url: https://artifacts.apis.io/avis-budget/skills/avis-budget-shop-and-book-a-rental-car.md
slug: avis-budget
tags:
- Fortune 500
- Car Rental
- Travel
- Mobility
- Fleet Management
- Transportation
- Reservations
- Vehicle Rental
- Partner API
- Hospitality
website: https://www.avisbudgetgroup.com/
---
