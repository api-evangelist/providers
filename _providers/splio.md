---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-11-28'
api_count: 3
apis:
- description: Referral coupon API published as a public Postman collection. Checks and burns coupons for a referrer or a newly referred prospect, authenticated by a SHA-256 hash of the coupon code concatenated with
  name: Splio Referral API
  slug: splio-referral-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Blacklist API from Splio — 4 operation(s) for blacklist.
  name: Splio Blacklist API
  slug: splio-blacklist-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Contact API from Splio — 13 operation(s) for contact.
  name: Splio Contact API
  slug: splio-contact-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Coupon API from Splio — 1 operation(s) for coupon.
  name: Splio Coupon API
  slug: splio-coupon-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Export API from Splio — 1 operation(s) for export.
  name: Splio Export API
  slug: splio-export-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Fields API from Splio — 9 operation(s) for fields.
  name: Splio Fields API
  slug: splio-fields-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Filter API from Splio — 1 operation(s) for filter.
  name: Splio Filter API
  slug: splio-filter-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The General API from Splio — 2 operation(s) for general.
  name: Splio General API
  slug: splio-general-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Group API from Splio — 5 operation(s) for group.
  name: Splio Group API
  slug: splio-group-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Loyalty API from Splio — 1 operation(s) for loyalty.
  name: Splio Loyalty API
  slug: splio-loyalty-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Members API from Splio — 6 operation(s) for members.
  name: Splio Members API
  slug: splio-members-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The One Shot API from Splio — 3 operation(s) for one shot.
  name: Splio One Shot API
  slug: splio-one-shot-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Points API from Splio — 2 operation(s) for points.
  name: Splio Points API
  slug: splio-points-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Programs API from Splio — 4 operation(s) for programs.
  name: Splio Programs API
  slug: splio-programs-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Reward API from Splio — 11 operation(s) for reward.
  name: Splio Reward API
  slug: splio-reward-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Reward stock and codes API from Splio — 1 operation(s) for reward stock and codes.
  name: Splio Reward stock and codes API
  slug: splio-reward-stock-and-codes-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Sales data API from Splio — 14 operation(s) for sales data.
  name: Splio Sales data API
  slug: splio-sales-data-api
- baseURL: https://api.splio.com
  baseurl_source: declared
  description: The Universe API from Splio — 2 operation(s) for universe.
  name: Splio Universe API
  slug: splio-universe-api
artifact_total: 28
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://splio.com/feed/
- group: other
  href: https://artifacts.apis.io/splio/capabilities/splio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/splio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-customer-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-customer-platform-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-messaging-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-messaging-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-campaign-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-campaign-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-campaign-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-campaign-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-content-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/splio/overlays/splio-interactions-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splio-interactions-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/splio/security/splio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://splio.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev-scp.splio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev-scp.splio.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dev-scp.splio.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dev-scp.splio.com/docs/how-splio-customer-platform-works
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.splio.com/kb/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.splio.com/kb/en
- group: company
  title: ''
  type: Blog
  url: https://splio.com/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Splio
- group: operate
  title: ''
  type: Roadmap
  url: https://helpcenter.splio.com/kb/en/splio-roadmap-446541
- group: start
  title: ''
  type: SignUp
  url: https://splio.com/en/book-a-demo/
- group: start
  title: ''
  type: Login
  url: https://www.sp-ring.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://splio.com/en/legal-notices/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://splio.com/en/personal-data-protection-policy/
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/10206569/TzRX9kyT
- group: operate
  title: ''
  type: StatusPage
  url: https://status.splio.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://helpcenter.splio.com/kb/en/splio-product-updates-405810
- group: agent
  href: https://artifacts.apis.io/splio/llms/splio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splio-llms.txt
- group: agent
  href: https://artifacts.apis.io/splio/well-known/splio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splio-well-known.yml
- group: other
  href: https://artifacts.apis.io/splio/well-known/splio-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/splio-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/splio/authentication/splio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/splio-authentication.yml
- group: design
  href: https://artifacts.apis.io/splio/conventions/splio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/splio-conventions.yml
- group: design
  href: https://artifacts.apis.io/splio/conventions/splio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/splio-conventions.yml
- group: design
  href: https://artifacts.apis.io/splio/lifecycle/splio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/splio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/splio/lifecycle/splio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/splio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/splio/conformance/splio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/splio-conformance.yml
- group: design
  href: https://artifacts.apis.io/splio/errors/splio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/splio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/splio/data-model/splio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/splio-data-model.yml
- group: build
  href: https://artifacts.apis.io/splio/packages/splio-packages.yml
  title: ''
  type: Packages
  url: packages/splio-packages.yml
- group: build
  href: https://artifacts.apis.io/splio/packages/splio-packages.yml
  title: ''
  type: SDKs
  url: packages/splio-packages.yml
- group: auth
  href: https://artifacts.apis.io/splio/conformance/splio-conformance.yml
  title: ''
  type: Compliance
  url: conformance/splio-conformance.yml
- group: design
  href: https://artifacts.apis.io/splio/components/splio-components.yml
  title: ''
  type: Components
  url: components/splio-components.yml
- group: operate
  href: https://artifacts.apis.io/splio/rate-limits/splio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/splio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/splio/plans/splio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/splio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/splio/changelog/splio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/splio-changelog.yml
- group: agent
  href: https://artifacts.apis.io/splio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/splio/terms/splio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/splio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/splio/privacy/splio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/splio-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/splio/data-license/splio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/splio-data-license.yml
created: '2026-08-29'
description: Splio is a Paris-headquartered customer marketing platform for retail, e-commerce, restaurant and travel brands, combining a Customer Data Platform, omnichannel marketing automation (email, SMS, WhatsApp, push), loyalty and rewards programs, mobile wallet cards and Tinyclues-derived predictive AI targeting into one "Splio Customer Platform". Brands integrate it through a JWT-authenticated REST API on api.splio.com covering contacts, custom fields, blacklists, orders, abandoned carts, products, stores, targeting groups and filters, loyalty members, points, tiers, programs and reward grant/burn, plus separate Messaging, Campaign, Content and Interactions APIs, a Datahub SFTP/CSV import path, and packaged connectors for Shopify, Magento, PrestaShop, Meta/Google/TikTok/Snapchat Ads, Criteo, Zendesk, OneSignal and Make.
finops:
- has_sources: true
  method: derived
  name: Splio Finops
  primary_unit: ''
  service_category: ''
  slug: splio-finops
  template: true
image: https://splio.com/wp-content/uploads/2022/05/3250_Splio_Logo_RGB-2.png
layout: provider
modified: '2026-10-06'
name: Splio
nav: Providers
network: true
overview: 'Splio publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Referral API, Blacklist API, Contact API, and 15 more. Tagged areas include Marketing Automation, Customer Data Platform, Loyalty, CRM, and Email Marketing.


  The Splio catalog on APIs.io includes 1 Spectral governance ruleset.


  Splio''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 41 more developer resources.'
plans:
- name: Splio Plans Pricing
  plan_count: 0
  slug: splio-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Splio Rate Limits
  slug: splio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Splio API Rules
  rule_count: 58
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 21
  slug: splio-rules
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 20.4
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 59.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.55
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 60.6
    developer_ergonomics: 70.8
    discoverability: 89.3
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 62.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.1
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 25.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/splio/splio-2026-09-02T160514.png
security:
- kind: authentication
  name: Splio Authentication
  slug: splio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Splio Domain Security
  slug: splio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: splio-enroll-loyalty-member
  slug: splio-enroll-loyalty-member
- name: splio-manage-consent-and-suppression
  slug: splio-manage-consent-and-suppression
- name: splio-send-transactional-email
  slug: splio-send-transactional-email
- name: splio-sync-ecommerce-data
  slug: splio-sync-ecommerce-data
slug: splio
tags:
- Marketing Automation
- Customer Data Platform
- Loyalty
- CRM
- Email Marketing
- SMS
- Mobile Wallet
- Retail
- E-Commerce
- Predictive AI
- Customer Engagement
- France
website: https://splio.com/en/
---
