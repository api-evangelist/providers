---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - https://www.rewardful.com/pricing
  - https://www.rewardful.com/llms.txt
  trial: true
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for programmatically managing campaigns, affiliates, referrals, commissions, payouts, and webhooks within a Rewardful account.
  name: Rewardful REST API
  slug: rewardful-rest-api
artifact_total: 15
asyncapis:
- description: ''
  name: Rewardful Webhooks
  slug: rewardful-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/rewardful/security/rewardful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rewardful-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rewardful.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.rewardful.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/rewardful
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rewardful/
- group: company
  title: ''
  type: Blog
  url: https://www.rewardful.com/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rewardful.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rewardful.com/
- group: other
  title: ''
  type: X
  url: https://x.com/getrewardful
- group: commercial
  href: https://artifacts.apis.io/rewardful/plans/rewardful-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rewardful-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rewardful/rate-limits/rewardful-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rewardful-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rewardful/finops/rewardful-finops.yml
  title: ''
  type: FinOps
  url: finops/rewardful-finops.yml
- group: design
  href: https://artifacts.apis.io/rewardful/json-ld/rewardful-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/rewardful-context.jsonld
- group: design
  href: https://artifacts.apis.io/rewardful/vocabulary/rewardful-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rewardful-vocabulary.yml
- group: company
  href: https://artifacts.apis.io/rewardful/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.rewardful.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.rewardful.com/readme
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.rewardful.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.rewardful.com/en/collections/1092743-frequently-asked-questions
- group: start
  title: ''
  type: SignUp
  url: https://app.getrewardful.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.getrewardful.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rewardful.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rewardful.com/privacy
- group: operate
  href: https://artifacts.apis.io/rewardful/changelog/rewardful-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rewardful-changelog.yml
- group: design
  href: https://artifacts.apis.io/rewardful/lifecycle/rewardful-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rewardful-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/rewardful/authentication/rewardful-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rewardful-authentication.yml
- group: design
  href: https://artifacts.apis.io/rewardful/conventions/rewardful-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rewardful-conventions.yml
- group: design
  href: https://artifacts.apis.io/rewardful/errors/rewardful-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rewardful-error-codes.yml
- group: design
  href: https://artifacts.apis.io/rewardful/data-model/rewardful-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rewardful-data-model.yml
- group: design
  href: https://artifacts.apis.io/rewardful/asyncapi/rewardful-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rewardful-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rewardful/conformance/rewardful-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rewardful-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.rewardful.com/trust-center
- group: auth
  href: https://artifacts.apis.io/rewardful/security/rewardful-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rewardful-trust-center.yml
- group: build
  href: https://artifacts.apis.io/rewardful/packages/rewardful-packages.yml
  title: ''
  type: Packages
  url: packages/rewardful-packages.yml
- group: design
  href: https://artifacts.apis.io/rewardful/components/rewardful-components.yml
  title: ''
  type: Components
  url: components/rewardful-components.yml
- group: agent
  href: https://artifacts.apis.io/rewardful/mcp/rewardful-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rewardful-mcp.yml
- group: build
  href: https://artifacts.apis.io/rewardful/mcp/rewardful-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rewardful-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rewardful/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rewardful/llms/rewardful-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rewardful-llms.txt
- group: commercial
  href: https://artifacts.apis.io/rewardful/terms/rewardful-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rewardful-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rewardful/privacy/rewardful-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rewardful-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rewardful/compliance/rewardful-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rewardful-compliance.yml
- group: other
  href: https://artifacts.apis.io/rewardful/eligibility/rewardful-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rewardful-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rewardful/ai-preferences/rewardful-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rewardful-ai-preferences.yml
created: '2026-06-13'
description: Rewardful is affiliate and referral management software for SaaS, connecting to Stripe or Paddle to track referrals and commissions automatically — adjusting for upgrades, downgrades, cancellations and refunds — and paying affiliates in bulk through PayPal or Wise. Its v1 REST API exposes campaigns, affiliates, affiliate links, affiliate coupons, referrals, commissions and payouts over HTTP Basic auth, alongside 33 signed webhook event types and a browser tracking script with a client-side JavaScript conversion API. A Stripe Premier Partner used by 3,000+ SaaS, tech and AI teams.
finops:
- has_sources: true
  method: derived
  name: Rewardful Finops
  primary_unit: payout
  service_category: ''
  slug: rewardful-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rewardful.png
jsonld:
- class_count: 15
  name: Rewardful Context
  property_count: 59
  slug: rewardful-context
layout: provider
mcp_servers:
- description: Rewardful serves a live, anonymous, remote MCP server from its own developer docs host. It is the GitBook documentation MCP (GitBook is Rewardful's docs platform), so its four tools operate over the D
  name: Rewardful Developer Center MCP Server
  slug: rewardful-developer-center
modified: '2026-08-14'
name: Rewardful
nav: Providers
network: true
overview: 'Rewardful is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Affiliate Tracking, Referral Programs, Software-as-a-Service, Stripe, and Commissions.


  The Rewardful catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 JSON-LD context.


  Rewardful''s developer surface includes documentation, engineering blog, pricing, getting-started guide, support, signup flow, changelog, and 37 more developer resources.'
plans:
- name: Rewardful Plans Pricing
  plan_count: 7
  slug: rewardful-plans-pricing
- name: Rewardful Price Estimates
  plan_count: 0
  slug: rewardful-price-estimates
random_paper: 12
rate_limits:
- limit_count: 1
  name: Rewardful Rate Limits
  slug: rewardful-rate-limits
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 65.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.51
  coverage:
    artifact_dirs: 34
    catalog_earned: 75.5
    catalog_earned_first_party: 20.0
    catalog_gap: 39.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 53.2
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 66.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rewardful/rewardful-2026-06-20T193058.png
security:
- kind: authentication
  name: Rewardful Authentication
  slug: rewardful-authentication
  summary_line: http-basic · 4 schemes
- kind: domain-security
  name: Rewardful Domain Security
  slug: rewardful-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rewardful Trust Center
  slug: rewardful-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Onboard an affiliate into a Rewardful campaign
  slug: rewardful-onboard-affiliate
  url: https://artifacts.apis.io/rewardful/skills/rewardful-onboard-affiliate.md
- name: Reconcile Rewardful commissions and settle a payout
  slug: rewardful-reconcile-commissions-and-payouts
  url: https://artifacts.apis.io/rewardful/skills/rewardful-reconcile-commissions-and-payouts.md
- name: SaaS Affiliate Marketing Expert Skill Powered by Rewardful
  slug: rewardful-saas-affiliate-marketing-expert
  url: https://artifacts.apis.io/rewardful/skills/rewardful-saas-affiliate-marketing-expert.md
- name: Verify and consume Rewardful webhooks
  slug: rewardful-verify-and-consume-webhooks
  url: https://artifacts.apis.io/rewardful/skills/rewardful-verify-and-consume-webhooks.md
slug: rewardful
tags:
- Affiliate Tracking
- Referral Programs
- Software-as-a-Service
- Stripe
- Commissions
- Payouts
- Affiliate Marketing
- Partner Programs
- Attribution
- Webhook
- Paddle
- Marketing
website: https://www.rewardful.com/
---
