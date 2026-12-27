---
access_model:
  confidence: medium
  label: Subscription requested through the Cat Digital Marketplace
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - docs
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Cat Digital Marketplace publishes a catalog of Caterpillar APIs spanning asset telematics, fleet management, fuel data, utilization, hours/odometer, and geofencing. Developers subscribe via the Ca
  name: Cat Digital Marketplace API
  slug: cat-digital-marketplace-api
- description: Caterpillar's implementation of the ISO 15143-3 (AEMP 2.0) mixed-fleet telematics standard. Publishes Fleet Snapshot (/fleet/{pageNumber}), Equipment Snapshot (/equipment/{equipmentId}) and Timeseries
  name: ISO 15143-3 (AEMP 2.0) API
  slug: iso-15143-3-aemp-api
- description: 'The next-generation VisionLink APIs let dealers and customers pull the fleet data VisionLink reports without mining it out of the application — Assets Operation, Assets Summary, Faults History, Asset '
  name: VisionLink APIs
  slug: visionlink-apis
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/caterpillar/finops/caterpillar-finops.yml
  title: ''
  type: FinOps
  url: finops/caterpillar-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://digital.cat.com/api-catalog-overview
- group: auth
  href: https://artifacts.apis.io/caterpillar/security/caterpillar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caterpillar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/caterpillar/security/caterpillar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/caterpillar-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/caterpillar
- group: auth
  href: https://artifacts.apis.io/caterpillar/authentication/caterpillar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/caterpillar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/caterpillar/scopes/caterpillar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/caterpillar-scopes.yml
- group: design
  href: https://artifacts.apis.io/caterpillar/conformance/caterpillar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/caterpillar-conformance.yml
- group: design
  href: https://artifacts.apis.io/caterpillar/errors/caterpillar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/caterpillar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/caterpillar/lifecycle/caterpillar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/caterpillar-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/caterpillar/lifecycle/caterpillar-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/caterpillar-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/caterpillar/conventions/caterpillar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/caterpillar-conventions.yml
- group: operate
  href: https://artifacts.apis.io/caterpillar/rate-limits/caterpillar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/caterpillar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/caterpillar/plans/caterpillar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/caterpillar-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/caterpillar/packages/caterpillar-packages.yml
  title: ''
  type: Packages
  url: packages/caterpillar-packages.yml
- group: agent
  href: https://artifacts.apis.io/caterpillar/well-known/caterpillar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caterpillar-well-known.yml
- group: other
  href: https://artifacts.apis.io/caterpillar/well-known/caterpillar-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/caterpillar-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/caterpillar/llms/caterpillar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caterpillar-llms.txt
- group: operate
  href: https://artifacts.apis.io/caterpillar/changelog/caterpillar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/caterpillar-changelog.yml
- group: agent
  href: https://artifacts.apis.io/caterpillar/mcp/caterpillar-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/caterpillar-mcp.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/caterpillar-inc
- group: company
  title: ''
  type: Website
  url: https://www.caterpillar.com/
- group: start
  title: ''
  type: Portal
  url: https://digital.cat.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://digital.cat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://digital.cat.com/api-catalog-overview
- group: docs
  title: ''
  type: APIReference
  url: https://digital.cat.com/development-guidelines
- group: start
  title: ''
  type: GettingStarted
  url: https://digital.cat.com/knowledge-hub/documentation/develop-cat-apis-getting-started
- group: build
  title: ''
  type: Postman
  url: https://digital.cat.com/knowledge-hub/document/iso-15143-3-aemp-20-api-postman-collection
- group: operate
  title: ''
  type: ChangeLog
  url: https://digital.cat.com/release-notes-manager
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CaterpillarInc
- group: company
  title: ''
  type: About
  url: https://www.caterpillar.com/en/company.html
- group: company
  title: ''
  type: Careers
  url: https://www.caterpillar.com/en/careers.html
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.caterpillar.com/en/investors.html
- group: operate
  title: ''
  type: PressReleases
  url: https://www.caterpillar.com/en/news.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.caterpillar.com/en/news.html
- group: operate
  title: ''
  type: Support
  url: https://digital.cat.com/knowledge-hub/faq
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.caterpillar.com/en/support.html
- group: operate
  title: ''
  type: Contact
  url: https://www.caterpillar.com/en/support/contact-us.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://digital.cat.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://digital.cat.com/privacy
- group: other
  title: ''
  type: Sitemap
  url: https://www.caterpillar.com/en/sitemap.html
- group: commercial
  href: https://artifacts.apis.io/caterpillar/terms/caterpillar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caterpillar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caterpillar/privacy/caterpillar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caterpillar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caterpillar/eligibility/caterpillar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caterpillar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caterpillar/ai-preferences/caterpillar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caterpillar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caterpillar/data-license/caterpillar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caterpillar-data-license.yml
created: '2026-03-21'
description: 'Caterpillar Inc. (NYSE: CAT) is the world''s leading manufacturer of construction and mining equipment, off-highway diesel and natural gas engines, industrial gas turbines, and diesel-electric locomotives. Its digital arm, Cat Digital, publishes developer APIs through the Cat Digital Marketplace (digital.cat.com) covering fleet, asset, fuel, and worksite telematics built on top of the Cat Connect and VisionLink data platforms. The callable surface runs on an Apigee gateway at services.cat.com (mirrored at api.cat.com) and is authorized by a PingFederate OAuth 2.0 / OpenID Connect authorization server at fedlogin.cat.com. Caterpillar implements the ISO 15143-3 (AEMP 2.0) mixed-fleet telematics standard, so a consumer that already speaks AEMP can read Cat machine data with no bespoke connector.'
finops:
- has_sources: true
  method: derived
  name: Caterpillar Finops
  primary_unit: ''
  service_category: ''
  slug: caterpillar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caterpillar.png
layout: provider
modified: '2026-09-05'
name: Caterpillar
nav: Providers
network: true
overview: 'Caterpillar is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including ISO 15143-3 (AEMP 2.0) API, VisionLink APIs, and 1 more. Tagged areas include Construction, Engines, Fortune 500, Heavy Equipment, and Locomotives.


  Caterpillar''s developer surface includes pricing, authentication, changelog, developer portal, documentation, API reference, getting-started guide, and 39 more developer resources.'
plans:
- name: Caterpillar Plans Pricing
  plan_count: 1
  slug: caterpillar-plans-pricing
press:
- date: ''
  title: Caterpillar Teams With NVIDIA to Revolutionize Heavy ...
  url: https://www.prnewswire.com/news-releases/caterpillar-teams-with-nvidia-to-revolutionize-heavy-industry-with-physical-ai-and-robotics-302655427.html
- date: ''
  title: Caterpillar isn't just adapting to the future, we're actively ...
  url: https://www.facebook.com/caterpillarinc/posts/caterpillar-isnt-just-adapting-to-the-future-were-actively-building-it-solving-o/1322800776550953/
- date: ''
  title: 'Artificial Intelligence: Transforming the Way We Help Our ...'
  url: https://www.caterpillar.com/en/news/caterpillarNews/2026/ai-transforming-way-we-help-customers.html
- date: ''
  title: Caterpillar pledges $100M to upskill workforce in AI era
  url: https://www.manufacturingdive.com/news/caterpillar-pledges-100-million-to-upskill-workforce-ai-era-centennial/746046/
- date: ''
  title: Corporate Press Releases
  url: https://www.caterpillar.com/en/news/corporate-press-releases.html
random_paper: 11
rate_limits:
- limit_count: 4
  name: Caterpillar Rate Limits
  slug: caterpillar-rate-limits
scopes:
- name: Caterpillar Scopes
  scope_count: 13
  slug: caterpillar-scopes
  summary_line: 13 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 41.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.45
  coverage:
    artifact_dirs: 30
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 80.4
    operational_transparency: 64.3
  previous_composite: 45.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caterpillar/caterpillar-2026-06-20T174051.png
security:
- kind: authentication
  name: Caterpillar Authentication
  slug: caterpillar-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Caterpillar Domain Security
  slug: caterpillar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Caterpillar Vulnerability Disclosure
  slug: caterpillar-vulnerability-disclosure
  summary_line: Hackerone
slug: caterpillar
tags:
- Construction
- Engines
- Fortune 500
- Heavy Equipment
- Locomotives
- Manufacturing
- Mining
- Telematics
- Fleet Management
- ISO 15143-3
- AEMP
website: https://www.caterpillar.com/
---
