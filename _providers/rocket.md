---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 13.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/rocket/plans/rocket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rocket-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.rocket.new/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rocket.new/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rocket.new/build/quick-start
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.rocket.new/changelog
- group: operate
  href: https://artifacts.apis.io/rocket/changelog/rocket-changelog.yml
  title: Changelog artifact
  type: ChangeLog
  url: changelog/rocket-changelog.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rocket.new/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rocket.new/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.rocket.new/signup
- group: start
  title: ''
  type: Login
  url: https://www.rocket.new/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rocket.new/terms-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rocket.new/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/rocket-878500942604038215
- group: agent
  href: https://artifacts.apis.io/rocket/llms/rocket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rocket-llms.txt
- group: auth
  href: https://artifacts.apis.io/rocket/security/rocket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocket-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rocket/terms/rocket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rocket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rocket/privacy/rocket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rocket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rocket/eligibility/rocket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rocket-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rocket/ai-preferences/rocket-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rocket-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rocket/data-license/rocket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rocket-data-license.yml
created: '2026-07-17'
description: 'Rocket (rocket.new) is an AI "vibe solutioning" platform for builders and founders that combines three products: Solve for market research and business analysis, Build for turning natural-language prompts or Figma designs into production-ready React, Next.js, and Flutter web and mobile apps, and Intelligence for tracking competitors across product, hiring, and funding signals. Build ships apps with one-click deploy to Netlify, custom domains, APK/App Store packaging, GitHub two-way code sync, and 26+ connectors (Stripe, Supabase, OpenAI, Anthropic, Twilio, HubSpot, and more) wired into the generated app from chat. Rocket is a no-code/AI app-builder product surface: it consumes external APIs (imported via Postman, cURL, or Swagger) rather than publishing its own public REST API, SDK, CLI, or MCP server. Backed by Accel, Electric Capital, and Sierra Ventures.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rocket.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.rocket.new over HTTP; 3 tools listed.
  name: Rocket MCP Server
  slug: rocket
modified: '2026-07-21'
name: Rocket
nav: Providers
network: true
overview: 'Rocket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, App Builder, No-Code, and Low-Code.


  Rocket''s developer surface includes documentation, getting-started guide, changelog, engineering blog, pricing, signup flow, support, and 13 more developer resources.'
plans:
- name: Rocket Plans Pricing
  plan_count: 5
  slug: rocket-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 17.9
      score: 3.1
      weight: 0.15
    base: 20.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.67
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.3
    operational_transparency: 14.3
  previous_composite: 18.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rocket/rocket-2026-09-02T154028.png
security:
- kind: domain-security
  name: Rocket Domain Security
  slug: rocket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rocket
tags:
- Company
- Artificial Intelligence
- App Builder
- No-Code
- Low-Code
- Developer Tools
- Web Development
- Mobile Development
- Generative AI
website: https://www.rocket.new/
---
