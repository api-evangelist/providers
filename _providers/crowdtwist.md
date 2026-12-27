---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api{client_id}.crowdtwist.com/v2
  baseurl_source: declared
  description: The core CrowdTwist REST/JSON API for loyalty program members and their points economy — create, read, update and delete members; award points for activities; read the activity, reward and badge catal
  name: Oracle CrowdTwist Loyalty and Engagement API
  slug: crowdtwist-loyalty
- description: The point-of-sale side of CrowdTwist, served from a separate templated host. Purchase posts a receipt with line items, tenders and coupons and returns the per-item point breakdown including bonus-camp
  name: Oracle CrowdTwist Commerce (POS) API
  slug: crowdtwist-commerce
artifact_total: 11
asyncapis:
- description: ''
  name: Crowdtwist Data Push Webhooks
  slug: crowdtwist-data-push-webhooks
collections:
- collection_type: postman
  name: CrowdTwist Starter Kit
  slug: postman-crowdtwist-starter-kit
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/contracts/docs/corporate_crowdtwist_cloud_service_descriptions_090320.pdf
- group: auth
  href: https://artifacts.apis.io/crowdtwist/security/crowdtwist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowdtwist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crowdtwist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/cloud/saas/marketing/crowdtwist-develop/index.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.oracle.com/en/cloud/saas/marketing/crowdtwist-develop/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oracle.com/en/cloud/saas/marketing/crowdtwist-develop/GettingStarted.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/cloud/saas/marketing/crowdtwist-develop/GettingStarted.html
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: build
  href: https://artifacts.apis.io/crowdtwist/postman/crowdtwist-starter-kit.postman_collection.json
  title: ''
  type: Postman
  url: postman/crowdtwist-starter-kit.postman_collection.json
- group: auth
  href: https://artifacts.apis.io/crowdtwist/authentication/crowdtwist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crowdtwist-authentication.yml
- group: design
  href: https://artifacts.apis.io/crowdtwist/conventions/crowdtwist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crowdtwist-conventions.yml
- group: design
  href: https://artifacts.apis.io/crowdtwist/errors/crowdtwist-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/crowdtwist-error-codes.yml
- group: design
  href: https://artifacts.apis.io/crowdtwist/lifecycle/crowdtwist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crowdtwist-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/crowdtwist/changelog/crowdtwist-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crowdtwist-changelog.yml
- group: design
  href: https://artifacts.apis.io/crowdtwist/asyncapi/crowdtwist-data-push-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/crowdtwist-data-push-webhooks.yml
- group: start
  href: https://artifacts.apis.io/crowdtwist/sandbox/crowdtwist-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crowdtwist-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/crowdtwist/plans/crowdtwist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crowdtwist-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crowdtwist/rate-limits/crowdtwist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crowdtwist-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/crowdtwist/data-model/crowdtwist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crowdtwist-data-model.yml
- group: design
  href: https://artifacts.apis.io/crowdtwist/conformance/crowdtwist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crowdtwist-conformance.yml
- group: build
  href: https://artifacts.apis.io/crowdtwist/packages/crowdtwist-packages.yml
  title: ''
  type: Packages
  url: packages/crowdtwist-packages.yml
- group: agent
  href: https://artifacts.apis.io/crowdtwist/llms/crowdtwist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crowdtwist-llms.txt
- group: auth
  href: https://artifacts.apis.io/crowdtwist/security/crowdtwist-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/crowdtwist-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crowdtwist/security/crowdtwist-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crowdtwist-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crowdtwist/security/crowdtwist-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crowdtwist-trust-center.yml
created: '2026-07-17'
description: CrowdTwist is a customer loyalty and engagement platform founded in New York City in 2009 and accelerated through Techstars. It lets consumer brands build multi-channel loyalty programs that reward customers for purchases, social sharing, referrals, and other engagement across web, mobile, email, and social channels, with points redeemable for rewards. CrowdTwist exposed a REST API for managing members, tracking earning and redemption activities, and administering points, tiers, and campaigns. Oracle acquired CrowdTwist in March 2019 and folded it into Oracle CX Marketing as Oracle CrowdTwist Loyalty and Engagement; the standalone crowdtwist.com site now redirects to Oracle and the developer documentation is hosted on Oracle Help Center.
finops:
- has_sources: true
  method: derived
  name: CrowdTwist Finops
  primary_unit: ''
  service_category: ''
  slug: crowdtwist-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crowdtwist.png
layout: provider
modified: '2026-08-13'
name: CrowdTwist
nav: Providers
network: true
overview: 'CrowdTwist is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Oracle CrowdTwist Loyalty and Engagement API, and 1 more. Tagged areas include Company, Loyalty, Customer Engagement, Marketing, and Gamification.


  The CrowdTwist catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  CrowdTwist''s developer surface includes pricing, documentation, API reference, getting-started guide, support, authentication, changelog, and 20 more developer resources.'
plans:
- name: CrowdTwist Plans Pricing
  plan_count: 5
  slug: crowdtwist-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: CrowdTwist Rate Limits
  slug: crowdtwist-rate-limits
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    base: 47.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.72
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 64.7
    discoverability: 66.1
    operational_transparency: 50.0
  previous_composite: 50.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crowdtwist/crowdtwist-2026-07-25T210811.png
security:
- kind: authentication
  name: CrowdTwist Authentication
  slug: crowdtwist-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: CrowdTwist Domain Security
  slug: crowdtwist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CrowdTwist Vulnerability Disclosure
  slug: crowdtwist-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: CrowdTwist Trust Center
  slug: crowdtwist-trust-center
  summary_line: trust center published
slug: crowdtwist
tags:
- Company
- Loyalty
- Customer Engagement
- Marketing
- Gamification
- Rewards
- Oracle
- CX Marketing
- Loyalty Programs
- Points
- Retail
- Commerce
- Segmentation
- Webhook
- Loyalty & Incentives
website: https://crowdtwist.com/
---
