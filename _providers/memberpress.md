---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 36.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WordPress MCP server shipped by the MemberPress AI Foundation add-on. It exposes membership, subscription, transaction, coupon, access-rule and reporting tools — MemberPress states 41 tools on a stand
  name: MemberPress AI Foundation MCP Server
  slug: ai-foundation-mcp
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: Verify the API key and inspect permissions.
  name: MemberPress Authentication API
  slug: memberpress-authentication-api
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: Discount codes applied at checkout.
  name: MemberPress Coupons API
  slug: memberpress-coupons-api
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: The MemberPress event log.
  name: MemberPress Events API
  slug: memberpress-events-api
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: Groups of memberships, used for pricing pages and upgrade paths.
  name: MemberPress Groups API
  slug: memberpress-groups-api
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: Members are the WordPress users MemberPress tracks.
  name: MemberPress Members API
  slug: memberpress-members-api
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: Memberships are the products members buy.
  name: MemberPress Memberships API
  slug: memberpress-memberships-api
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: Scheduled member emails triggered by events.
  name: MemberPress Reminders API
  slug: memberpress-reminders-api
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: Smart Rules that protect content and drip access.
  name: MemberPress Rules API
  slug: memberpress-rules-api
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: Recurring billing agreements.
  name: MemberPress Subscriptions API
  slug: memberpress-subscriptions-api
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: One-time and recurring payment records.
  name: MemberPress Transactions API
  slug: memberpress-transactions-api
- baseURL: https://{site}/wp-json/mp/v1
  baseurl_source: declared
  description: Subscribe callback URLs to MemberPress events.
  name: MemberPress Webhooks API
  slug: memberpress-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Memberpress Webhooks
  slug: memberpress-webhooks
collections:
- collection_type: open
  name: MemberPress Developer Tools REST API
  slug: open-memberpress-developer-tools
common:
- group: other
  href: https://artifacts.apis.io/memberpress/overlays/memberpress-developer-tools-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/memberpress-developer-tools-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/memberpress/security/memberpress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memberpress-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memberpress.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://memberpress.com/addons/developer-tools/
- group: docs
  title: ''
  type: Documentation
  url: https://memberpress.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/caseproof/memberpress-rest-api-documentation#core-resources-and-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://memberpress.com/docs/overview-of-using-the-developer-tools/
- group: operate
  title: ''
  type: Support
  url: https://memberpress.com/support/
- group: company
  title: ''
  type: Blog
  url: https://memberpress.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://memberpress.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/caseproof
- group: commercial
  title: ''
  type: Pricing
  url: https://memberpress.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://memberpress.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://memberpress.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memberpress.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memberpress.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://memberpress.com/changelog/
- group: build
  href: https://artifacts.apis.io/memberpress/postman/memberpress-api-postman-collection.json
  title: ''
  type: Postman
  url: postman/memberpress-api-postman-collection.json
- group: build
  href: https://artifacts.apis.io/memberpress/packages/memberpress-packages.yml
  title: ''
  type: Packages
  url: packages/memberpress-packages.yml
- group: build
  href: https://artifacts.apis.io/memberpress/packages/memberpress-packages.yml
  title: ''
  type: SDKs
  url: packages/memberpress-packages.yml
- group: agent
  href: https://artifacts.apis.io/memberpress/llms/memberpress-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memberpress-llms.txt
- group: agent
  href: https://artifacts.apis.io/memberpress/mcp/memberpress-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/memberpress-mcp.yml
- group: design
  href: https://artifacts.apis.io/memberpress/asyncapi/memberpress-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/memberpress-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/memberpress/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/memberpress/authentication/memberpress-authentication.yml
  title: ''
  type: Authentication
  url: authentication/memberpress-authentication.yml
- group: design
  href: https://artifacts.apis.io/memberpress/errors/memberpress-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/memberpress-error-codes.yml
- group: design
  href: https://artifacts.apis.io/memberpress/conventions/memberpress-conventions.yml
  title: ''
  type: Conventions
  url: conventions/memberpress-conventions.yml
- group: design
  href: https://artifacts.apis.io/memberpress/lifecycle/memberpress-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/memberpress-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/memberpress/conformance/memberpress-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memberpress-conformance.yml
- group: design
  href: https://artifacts.apis.io/memberpress/data-model/memberpress-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memberpress-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/memberpress/plans/memberpress-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memberpress-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/memberpress/rate-limits/memberpress-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/memberpress-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/memberpress/changelog/memberpress-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/memberpress-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/memberpress/terms/memberpress-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/memberpress-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/memberpress/privacy/memberpress-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/memberpress-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/memberpress/eligibility/memberpress-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/memberpress-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/memberpress/data-license/memberpress-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/memberpress-data-license.yml
created: '2026-08-12'
description: MemberPress is a WordPress membership, course and subscription-commerce plugin built by Caseproof. It turns a self-hosted WordPress site into a paid membership business — content protection through Smart Rules, memberships and groups as products, coupons, transactions, recurring subscriptions across Stripe, PayPal, Square and Authorize.net, courses and quizzes, ClubSuite communities and CoachKit coaching. Its developer surface is the Developer Tools add-on, which exposes a REST API under the WordPress namespace /wp-json/mp/v1 on the site owner's own installation, plus a webhook subscription surface for fourteen membership and billing events. The AI Foundation add-on ships a WordPress MCP server that lets Claude, Cursor and VS Code read and act on membership data directly.
finops:
- has_sources: true
  method: derived
  name: MemberPress Finops
  primary_unit: site/plan
  service_category: ''
  slug: memberpress-finops
  template: false
image: https://memberpress.com/wp-content/uploads/2022/10/mp-icon-RGB_Icon-01.jpg
layout: provider
mcp_servers:
- description: ''
  name: MemberPress AI Foundation
  slug: memberpress-ai-foundation
modified: '2026-08-12'
name: MemberPress
nav: Providers
network: true
overview: 'MemberPress publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Authentication API, Coupons API, Events API, and 9 more. Tagged areas include Company, Membership, Subscription, WordPress, and Payments.


  The MemberPress catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MemberPress'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: MemberPress Plans Pricing
  plan_count: 3
  slug: memberpress-plans-pricing
- name: MemberPress Price Estimates
  plan_count: 0
  slug: memberpress-price-estimates
random_paper: 29
rate_limits:
- limit_count: 0
  name: MemberPress Rate Limits
  slug: memberpress-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: MemberPress API Rules
  rule_count: 75
  severity_counts:
    error: 71
    hint: 0
    info: 1
    warn: 3
  slug: memberpress-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.3
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 25.5
    developer_ergonomics: 68.7
    discoverability: 71.7
    operational_transparency: 26.2
  previous_composite: 48.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 11
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/memberpress/memberpress-2026-08-17T081042.png
security:
- kind: authentication
  name: MemberPress Authentication
  slug: memberpress-authentication
  summary_line: apiKey/wordpress-capability · 3 schemes
- kind: domain-security
  name: MemberPress Domain Security
  slug: memberpress-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: memberpress-cancel-and-refund
  slug: memberpress-cancel-and-refund
  url: https://artifacts.apis.io/memberpress/skills/memberpress-cancel-and-refund.md
- name: memberpress-onboard-member
  slug: memberpress-onboard-member
  url: https://artifacts.apis.io/memberpress/skills/memberpress-onboard-member.md
- name: memberpress-protect-content
  slug: memberpress-protect-content
  url: https://artifacts.apis.io/memberpress/skills/memberpress-protect-content.md
slug: memberpress
tags:
- Company
- Membership
- Subscription
- WordPress
- Payments
- E-Commerce
- Courses
- Content Management
- Webhook
- MCP
website: https://memberpress.com/
---
