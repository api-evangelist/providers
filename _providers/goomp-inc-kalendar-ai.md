---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: bearer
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The API host behind the Cockpit AI (formerly Kalendar AI) product. The root of https://api.oncockpit.ai returns HTTP 200 with {"name":"Cockpit AI API","status":"active"} and /health returns OK, and th
  name: Cockpit AI API
  slug: cockpit-ai-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://oncockpit.ai/blog/
- group: auth
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/security/goomp-inc-kalendar-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goomp-inc-kalendar-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oncockpit.ai
- group: start
  title: ''
  type: SignUp
  url: https://oncockpit.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oncockpit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oncockpit.ai/privacy
- group: agent
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/well-known/goomp-inc-kalendar-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goomp-inc-kalendar-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/authentication/goomp-inc-kalendar-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goomp-inc-kalendar-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/scopes/goomp-inc-kalendar-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/goomp-inc-kalendar-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/conformance/goomp-inc-kalendar-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goomp-inc-kalendar-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/lifecycle/goomp-inc-kalendar-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goomp-inc-kalendar-ai-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/plans/goomp-inc-kalendar-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goomp-inc-kalendar-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/rate-limits/goomp-inc-kalendar-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goomp-inc-kalendar-ai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/llms/goomp-inc-kalendar-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goomp-inc-kalendar-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/terms/goomp-inc-kalendar-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goomp-inc-kalendar-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/privacy/goomp-inc-kalendar-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goomp-inc-kalendar-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/eligibility/goomp-inc-kalendar-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goomp-inc-kalendar-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goomp-inc-kalendar-ai/ai-preferences/goomp-inc-kalendar-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goomp-inc-kalendar-ai-ai-preferences.yml
created: '2026-07-17'
description: Kalendar AI (Goomp Inc / Kalendar Inc, a Delaware corporation operating from New York) is an autonomous AI sales-agent platform that automates B2B outbound prospecting end to end. It sources ideal-customer prospects from a database of hundreds of millions of professionals and companies, generates and sends personalized outreach through dedicated AI-managed mailbox infrastructure, qualifies replies, and books meetings directly onto the user's calendar. As of the 2026-08-13 enrichment pass the company has rebranded to Cockpit AI and migrated to oncockpit.ai — kalendar.ai now 301-redirects site-wide, and the new site's robots.txt carries an explicit "Block legacy Kalendar.ai paths" section. The product is now framed as named AI workers you "hire" (Vinay for outbound, Amara), which research prospects, draft proposal documents, send from the customer's own email and LinkedIn accounts, and book meetings, with a human approval step before anything ships. Investors named on the site
  are 500 Global, Boost VC, Asymmetry Ventures and Village Global. The company runs a live API host (api.oncockpit.ai, which self-identifies as the "Cockpit AI API") and still serves a legacy ChatGPT plugin manifest at /.well-known/ai-plugin.json declaring OAuth with read/write scopes, but it publishes no developer portal, no API reference, no OpenAPI, no SDK, no webhook catalog, no MCP server and no pricing page.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goomp-inc-kalendar-ai.png
layout: provider
modified: '2026-10-06'
name: Goomp Inc, Kalendar AI
nav: Providers
network: true
overview: 'Goomp Inc, Kalendar AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, Sales Automation, and Outbound.


  Goomp Inc, Kalendar AI''s developer surface includes engineering blog, signup flow, authentication, and 15 more developer resources.'
plans:
- name: Goomp Inc, Kalendar AI Plans Pricing
  plan_count: 0
  slug: goomp-inc-kalendar-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Goomp Inc, Kalendar AI Rate Limits
  slug: goomp-inc-kalendar-ai-rate-limits
scopes:
- name: Goomp Inc, Kalendar AI Scopes
  scope_count: 2
  slug: goomp-inc-kalendar-ai-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 12.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goomp-inc-kalendar-ai/goomp-inc-kalendar-ai-2026-07-25T220105.png
security:
- kind: authentication
  name: Goomp Inc, Kalendar AI Authentication
  slug: goomp-inc-kalendar-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Goomp Inc, Kalendar AI Domain Security
  slug: goomp-inc-kalendar-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goomp-inc-kalendar-ai
tags:
- Company
- Artificial Intelligence
- Sales
- Sales Automation
- Outbound
- Lead Generation
- Scheduling
- Agents
- Email
- CRM
website: https://oncockpit.ai
---
