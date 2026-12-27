---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sintra/security/sintra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sintra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sintra.ai
- group: docs
  title: ''
  type: Documentation
  url: https://help.sintra.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sintra.ai/en/articles/13161738-how-to-get-started-with-sintra
- group: operate
  title: ''
  type: Support
  url: https://help.sintra.ai
- group: company
  title: ''
  type: Blog
  url: https://sintra.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sintra.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.sintra.ai/login
- group: start
  title: ''
  type: Login
  url: https://app.sintra.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sintra.ai/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sintra.ai/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/sintra/llms/sintra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sintra-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sintra/plans/sintra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sintra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sintra/rate-limits/sintra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sintra-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/sintra/packages/sintra-packages.yml
  title: ''
  type: Packages
  url: packages/sintra-packages.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://wishlist.sintra.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sintra-ai
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.sintra.ai
- group: commercial
  href: https://artifacts.apis.io/sintra/terms/sintra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sintra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sintra/privacy/sintra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sintra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sintra/eligibility/sintra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sintra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sintra/ai-preferences/sintra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sintra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sintra/data-license/sintra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sintra-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: 'Sintra''s own help center states it outright — "Unlike a public API, which Sintra does not provide" — and the surface agrees: api.sintra.ai is a live FastAPI backend for the web and mobile apps that returns {"detail":"Not Found"} on every path with /docs, /redoc and /openapi.json all disabled, and no docs., developer. or developers.sintra.ai host resolves at all.'
  evidence:
  - status: 200
    url: https://help.sintra.ai/en/articles/12929400-integrations-explained
  - status: 404
    url: https://api.sintra.ai/openapi.json
  - status: 404
    url: https://api.sintra.ai/docs
  - status: 404
    url: https://sintra.ai/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Sintra is a no-code AI-employees platform that gives small businesses a team of role-based digital workers. It ships 12 specialized AI helpers — such as Soshie (social media), Cassie (customer support), Seomi (SEO), Buddy, and Vizzy (meeting notetaker) — that handle social media, inbox, content, customer support, SEO, and sales and business operations. Users chat with helpers, schedule recurring background tasks, build custom helpers with the Helper Builder, and connect tools like Facebook, Instagram, Gmail, Google Calendar, Outlook, Google Drive, Notion, and Strava through consumer OAuth integrations. Sintra is a portfolio company of Earlybird Venture Capital. As of this profile Sintra publishes no public developer API, OpenAPI, or API reference — it is an end-user low-code product rather than a developer platform.
image: https://cdn.prod.website-files.com/661d4f6d81ac1042b721396c/6644bb86873663f1db3a68cd_sintra-home-opengraph.jpg
layout: provider
modified: '2026-08-13'
name: Sintra
nav: Providers
network: true
overview: 'Sintra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, AI Employees, and Automation.


  Sintra''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Sintra Plans Pricing
  plan_count: 3
  slug: sintra-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Sintra Rate Limits
  slug: sintra-rate-limits
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 26.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 71.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 26.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sintra/sintra-2026-09-02T155630.png
security:
- kind: domain-security
  name: Sintra Domain Security
  slug: sintra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sintra
tags:
- Company
- Artificial Intelligence
- AI Agents
- AI Employees
- Automation
- No-Code
- Productivity
- Customer Service
- Marketing
- Software-as-a-Service
- Small Business
website: https://sintra.ai
---
