---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.launchrock.com/
- group: other
  title: ''
  type: HowItWorks
  url: https://www.launchrock.com/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://www.launchrock.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.launchrock.com/signup/register
- group: start
  title: ''
  type: Login
  url: https://www.launchrock.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.launchrock.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.startups.com/knowledge/launchrock
- group: operate
  title: ''
  type: Community
  url: https://www.launchrock.com/community
- group: other
  title: ''
  type: Education
  url: https://www.launchrock.com/education
- group: other
  title: ''
  type: Showcase
  url: https://www.launchrock.com/browse
- group: company
  title: ''
  type: About
  url: https://www.launchrock.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.launchrock.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.launchrock.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/launchrock/security/launchrock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchrock-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/launchrock/llms/launchrock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchrock-llms.txt
- group: commercial
  href: https://artifacts.apis.io/launchrock/plans/launchrock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchrock-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/launchrock/packages/launchrock-packages.yml
  title: ''
  type: Packages
  url: packages/launchrock-packages.yml
- group: operate
  href: https://artifacts.apis.io/launchrock/rate-limits/launchrock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/launchrock-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/launchrock/terms/launchrock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/launchrock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/launchrock/privacy/launchrock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/launchrock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/launchrock/eligibility/launchrock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/launchrock-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/launchrock/ai-preferences/launchrock-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/launchrock-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/launchrock/data-license/launchrock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/launchrock-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Launchrock ships only an end-user landing-page builder; the single live machine surface on its domain is an internal Apollo GraphQL endpoint at /graphql that backs the Startups.com web app, with introspection disabled in production and no schema, reference or developer terms published anywhere.
  evidence:
  - status: 400
    url: https://www.launchrock.com/graphql
  - status: 404
    url: https://www.launchrock.com/openapi.json
  - status: 404
    url: https://www.launchrock.com/.well-known/agent-card.json
  - status: 404
    url: https://www.launchrock.com/developers
  - status: 404
    url: https://api.github.com/orgs/launchrock
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Launchrock is a hosted launch-page and customer-acquisition tool for early-stage founders. It provides a drag-and-drop WYSIWYG builder for pre-launch marketing pages, email capture forms, viral referral and social-sharing mechanics, and simple survey questions, so a founder can stand up a "coming soon" site and collect a waitlist of early users before a product ships. The platform pairs the builder with an education layer of founder courses, masterclass videos and how-to guides on customer acquisition, plus a community of mentors and founders. Launchrock is operated as one product line of the Startups.com platform, alongside Fundable, Bizplan and Clarity.fm, and is bundled into the Startups Unlimited subscription; its help content is served from the Startups.com knowledge base. Vevo, HotelTonight and theCHIVE are cited as sites that launched on the platform. Launchrock was originally a 500 Global (500 Startups) portfolio company. As of this profile Launchrock publishes no public
  API, developer portal, API reference, OpenAPI description, SDKs, CLI, webhook catalog or sandbox; delivery is entirely through the hosted web application.
image: https://s3.amazonaws.com/app-assets.startups.com/launchrock-share-default.jpg
layout: provider
modified: '2026-08-13'
name: LaunchRock
nav: Providers
network: true
overview: 'LaunchRock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Landing Pages, Website Builder, No-Code, and Customer Acquisition.


  LaunchRock''s developer surface includes pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: LaunchRock Plans Pricing
  plan_count: 3
  slug: launchrock-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: LaunchRock Rate Limits
  slug: launchrock-rate-limits
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launchrock/launchrock-2026-07-25T224622.png
security:
- kind: domain-security
  name: LaunchRock Domain Security
  slug: launchrock-domain-security
  summary_line: TLSv1.3 · DMARC
slug: launchrock
tags:
- Company
- Landing Pages
- Website Builder
- No-Code
- Customer Acquisition
- Email Capture
- Waitlist
- Product Launch
- Startups
- Marketing
website: https://www.launchrock.com/
---
