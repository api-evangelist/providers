---
access_model:
  confidence: high
  label: Self-service with a free tier
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://keepface.com/pricing
  - https://keepface.com/ai-info
  - https://keepface.com/signup
  - https://help.keepface.com/brand/integrations/manage-with-claude-code/
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 31.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The public server-side affiliate tracking API for Keepface. Brands POST sale and refund events from their own backend (or from Shopify, or from the browser JS pixel) and Keepface attributes them to th
  name: Keepface Affiliate API v2
  slug: affiliate
- description: A hosted, remote Model Context Protocol server that exposes 94 actions across the Keepface brand workspace — discovery, lists, campaigns, outreach, reporting, affiliate, wallet (read-only), CRM, brand
  name: Keepface MCP Server
  slug: mcp
artifact_total: 10
asyncapis:
- description: ''
  name: Keepface Affiliate Webhooks
  slug: keepface-affiliate-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://keepface.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.keepface.com
- group: operate
  title: ''
  type: Support
  url: https://help.keepface.com
- group: commercial
  title: ''
  type: Pricing
  url: https://keepface.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://keepface.com/signup
- group: start
  title: ''
  type: Login
  url: https://keepface.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keepface.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keepface.com/privacy
- group: auth
  href: https://artifacts.apis.io/keepface/security/keepface-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keepface-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://help.keepface.com/brand/affiliate-program/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.keepface.com/brand/getting-started/welcome/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.keepface.com
- group: agent
  href: https://artifacts.apis.io/keepface/llms/keepface-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keepface-llms.txt
- group: agent
  href: https://artifacts.apis.io/keepface/mcp/keepface-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keepface-mcp.yml
- group: auth
  href: https://artifacts.apis.io/keepface/authentication/keepface-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keepface-authentication.yml
- group: auth
  href: https://artifacts.apis.io/keepface/scopes/keepface-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/keepface-scopes.yml
- group: design
  href: https://artifacts.apis.io/keepface/conventions/keepface-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keepface-conventions.yml
- group: design
  href: https://artifacts.apis.io/keepface/conventions/keepface-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/keepface-conventions.yml
- group: operate
  href: https://artifacts.apis.io/keepface/rate-limits/keepface-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keepface-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/keepface/errors/keepface-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/keepface-problem-types.yml
- group: design
  href: https://artifacts.apis.io/keepface/lifecycle/keepface-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/keepface-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://help.keepface.com/brand/affiliate-program/api-reference/
- group: operate
  href: https://artifacts.apis.io/keepface/changelog/keepface-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/keepface-changelog.yml
- group: design
  href: https://artifacts.apis.io/keepface/conformance/keepface-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keepface-conformance.yml
- group: design
  href: https://artifacts.apis.io/keepface/asyncapi/keepface-affiliate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/keepface-affiliate-webhooks.yml
- group: design
  href: https://artifacts.apis.io/keepface/data-model/keepface-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keepface-data-model.yml
- group: build
  href: https://artifacts.apis.io/keepface/packages/keepface-packages.yml
  title: ''
  type: Packages
  url: packages/keepface-packages.yml
- group: commercial
  href: https://artifacts.apis.io/keepface/plans/keepface-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keepface-plans-pricing.yml
- group: other
  title: ''
  type: CookiePolicy
  url: https://keepface.com/cookie-policy
- group: commercial
  title: ''
  type: UserAgreement
  url: https://keepface.com/user-agreement
- group: auth
  title: ''
  type: GDPR
  url: https://keepface.com/gdpr
- group: other
  title: ''
  type: Glossary
  url: https://keepface.com/resources/glossary
- group: docs
  title: ''
  type: Guides
  url: https://keepface.com/resources/guides
- group: commercial
  href: https://artifacts.apis.io/keepface/terms/keepface-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/keepface-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/keepface/privacy/keepface-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keepface-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/keepface/deprecation/keepface-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/keepface-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/keepface/eligibility/keepface-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/keepface-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/keepface/ai-preferences/keepface-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/keepface-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/keepface/data-license/keepface-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/keepface-data-license.yml
created: '2026-07-17'
description: KeepFace is an all-in-one influencer marketing platform that helps brands, agencies, and enterprises discover, manage, and measure creator campaigns at scale. The platform spans creator discovery and CRM across 2M+ influencers in 43 countries, campaign management from brief through outreach, contract, and content approval, AI-driven brand-safety scoring and sentiment analysis of posts, real-time performance reporting (engagement rate, estimated media value, deletion-proof post archives), affiliate link tracking with pay-on-attributed-sales commissioning, and customer and employee advocacy programs. KeepFace is a portfolio company of 500 Global.
finops:
- has_sources: true
  method: derived
  name: KeepFace Finops
  primary_unit: ''
  service_category: ''
  slug: keepface-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keepface.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.keepface.com over HTTP requiring an API key; 94 tools listed.
  name: KeepFace MCP Server
  slug: keepface
modified: '2026-08-13'
name: KeepFace
nav: Providers
network: true
overview: 'KeepFace is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Creator Economy, Marketing, and Social Media.


  The KeepFace catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  KeepFace''s developer surface includes documentation, support, pricing, signup flow, API reference, getting-started guide, authentication, and 32 more developer resources.'
plans:
- name: KeepFace Plans Pricing
  plan_count: 0
  slug: keepface-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 6
  name: KeepFace Rate Limits
  slug: keepface-rate-limits
scopes:
- name: KeepFace Scopes
  scope_count: 11
  slug: keepface-scopes
  summary_line: 11 scopes
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 44.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.0
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 47.0
  provenance:
    conformance: derived
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keepface/keepface-2026-07-25T223555.png
security:
- kind: authentication
  name: KeepFace Authentication
  slug: keepface-authentication
  summary_line: hmac/bearer/origin-allowlist/none · 5 schemes
- kind: domain-security
  name: KeepFace Domain Security
  slug: keepface-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keepface
tags:
- Company
- Influencer Marketing
- Creator Economy
- Marketing
- Social Media
- Affiliate Marketing
- Advocacy
- Campaign Management
- MCP
- AI Agents
- Attribution
- Webhook
website: https://keepface.com
---
