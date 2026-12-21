---
access_model:
  confidence: high
  label: Gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.smartcustomer.com/business/pricing
  - https://api.sitejabber.com/
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Authentication API from SiteJabber — 1 operation(s) for authentication.
  name: SiteJabber Authentication API
  slug: sitejabber-authentication-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Business Info API from SiteJabber — 2 operation(s) for business info.
  name: SiteJabber Business Info API
  slug: sitejabber-business-info-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Business Questions API from SiteJabber — 1 operation(s) for business questions.
  name: SiteJabber Business Questions API
  slug: sitejabber-business-questions-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Messages API from SiteJabber — 2 operation(s) for messages.
  name: SiteJabber Messages API
  slug: sitejabber-messages-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Partners API from SiteJabber — 2 operation(s) for partners.
  name: SiteJabber Partners API
  slug: sitejabber-partners-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Privacy API from SiteJabber — 2 operation(s) for privacy.
  name: SiteJabber Privacy API
  slug: sitejabber-privacy-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Product Questions API from SiteJabber — 1 operation(s) for product questions.
  name: SiteJabber Product Questions API
  slug: sitejabber-product-questions-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Product Review Requests API from SiteJabber — 2 operation(s) for product review requests.
  name: SiteJabber Product Review Requests API
  slug: sitejabber-product-review-requests-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Product Reviews API from SiteJabber — 5 operation(s) for product reviews.
  name: SiteJabber Product Reviews API
  slug: sitejabber-product-reviews-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Products API from SiteJabber — 4 operation(s) for products.
  name: SiteJabber Products API
  slug: sitejabber-products-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Resolution Attempts API from SiteJabber — 1 operation(s) for resolution attempts.
  name: SiteJabber Resolution Attempts API
  slug: sitejabber-resolution-attempts-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Review Comments API from SiteJabber — 2 operation(s) for review comments.
  name: SiteJabber Review Comments API
  slug: sitejabber-review-comments-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Review Requests API from SiteJabber — 2 operation(s) for review requests.
  name: SiteJabber Review Requests API
  slug: sitejabber-review-requests-api
- baseURL: https://api.smartcustomer.com/v1
  baseurl_source: declared
  description: The Reviews API from SiteJabber — 4 operation(s) for reviews.
  name: SiteJabber Reviews API
  slug: sitejabber-reviews-api
artifact_total: 25
collections:
- collection_type: open
  name: SmartCustomer (Sitejabber) Business API
  slug: open-sitejabber-business-api
common:
- group: operate
  href: https://artifacts.apis.io/sitejabber/rate-limits/sitejabber-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sitejabber-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/sitejabber/capabilities/sitejabber-capability-edges.yml
  title: SiteJabber Business Capability Map
  type: CapabilityMap
  url: capabilities/sitejabber-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sitejabber/overlays/sitejabber-business-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sitejabber-business-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sitejabber/mcp/sitejabber-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sitejabber-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sitejabber/security/sitejabber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitejabber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartcustomer.com
- group: start
  title: ''
  type: Login
  url: https://www.smartcustomer.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartcustomer.com/business/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartcustomer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartcustomer.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.smartcustomer.com/contact-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sitejabber.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.sitejabber.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smartcustomer-reviews
- group: start
  title: ''
  type: SignUp
  url: https://www.smartcustomer.com/registration
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.smartcustomer.com/faq
- group: build
  href: https://artifacts.apis.io/sitejabber/packages/sitejabber-packages.yml
  title: ''
  type: Packages
  url: packages/sitejabber-packages.yml
- group: build
  href: https://artifacts.apis.io/sitejabber/packages/sitejabber-packages.yml
  title: ''
  type: SDKs
  url: packages/sitejabber-packages.yml
- group: agent
  href: https://artifacts.apis.io/sitejabber/llms/sitejabber-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitejabber-llms.txt
- group: agent
  href: https://artifacts.apis.io/sitejabber/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sitejabber/conformance/sitejabber-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sitejabber-conformance.yml
- group: design
  href: https://artifacts.apis.io/sitejabber/lifecycle/sitejabber-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sitejabber-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/sitejabber/plans/sitejabber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitejabber-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sitejabber/components/sitejabber-components.yml
  title: ''
  type: Components
  url: components/sitejabber-components.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.smartcustomer.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://smartcustomer.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: 'SiteJabber is a consumer review platform, rebranded as SmartCustomer at smartcustomer.com, where shoppers read and write reviews about online businesses, services and products. Operating for over twenty years, it emphasizes consumer protection through review moderation and verification, and offers a browser extension that surfaces business ratings while users browse. On the business side it is an official Google Review Partner that distributes verified reviews to Google Seller Ratings, Google Business profiles and Google Shopping Ads, and it sells review sourcing, moderation, showcasing widgets, competitive intelligence and e-commerce integrations across four contact-sales packages. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. It does publish a developer API: the SmartCustomer Business API, a 31-operation REST surface documented at api.sitejabber.com covering business ratings, consumer reviews and moderation, reviewer messaging,
  review requests by email and SMS, a full product-review and catalog surface, and two CCPA-shaped customer-privacy operations. A prior enrichment pass recorded no API; that was wrong — the reference is served from the pre-rebrand api.sitejabber.com host, which is not linked from the current consumer or business site navigation.'
finops:
- has_sources: true
  method: derived
  name: SiteJabber Finops
  primary_unit: ''
  service_category: ''
  slug: sitejabber-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sitejabber.png
layout: provider
modified: '2026-08-13'
name: SiteJabber
nav: Providers
network: true
overview: 'SiteJabber publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Business Info API, Business Questions API, and 11 more. Tagged areas include Company, Reviews, Consumer Reviews, Product Reviews, and Reputation Management.


  The SiteJabber catalog on APIs.io includes 1 Spectral governance ruleset.


  SiteJabber''s developer surface includes pricing, support, documentation, signup flow, and 22 more developer resources.'
plans:
- name: SiteJabber Plans Pricing
  plan_count: 4
  slug: sitejabber-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: SiteJabber Rate Limits
  slug: sitejabber-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: SiteJabber API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 4
  slug: sitejabber-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.99
  coverage:
    artifact_dirs: 31
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 56.2
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 43.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sitejabber/sitejabber-2026-08-17T081908.png
security:
- kind: authentication
  name: SiteJabber Authentication
  slug: sitejabber-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SiteJabber Domain Security
  slug: sitejabber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: sitejabber-handle-privacy-requests
  slug: sitejabber-handle-privacy-requests
- name: sitejabber-monitor-and-respond-to-reviews
  slug: sitejabber-monitor-and-respond-to-reviews
- name: sitejabber-request-reviews-after-purchase
  slug: sitejabber-request-reviews-after-purchase
- name: sitejabber-sync-product-catalog-and-reviews
  slug: sitejabber-sync-product-catalog-and-reviews
slug: sitejabber
tags:
- Company
- Reviews
- Consumer Reviews
- Product Reviews
- Reputation Management
- Reviews Management
- E-Commerce
- Trust and Safety
- Google Seller Ratings
- Customer Feedback
- Ratings
- Privacy
website: https://www.smartcustomer.com
---
