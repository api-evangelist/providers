---
access_model:
  confidence: high
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.kompyte.com/plans
  - https://www.kompyte.com/register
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
  url: https://kompyte.com
- group: company
  title: ''
  type: Blog
  url: https://www.kompyte.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kompyte.com/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kompyte.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://www.kompyte.com/register
- group: start
  title: ''
  type: Login
  url: https://phi.kompyte.pro/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kompyte.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kompyte.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.kompyte.com/integrations
- group: other
  title: ''
  type: CaseStudies
  url: https://www.kompyte.com/case-studies/
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.kompyte.pro/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.kompyte.pro/en/
- group: operate
  title: ''
  type: SLA
  url: https://www.kompyte.com/sla/
- group: agent
  href: https://artifacts.apis.io/kompyte/llms/kompyte-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kompyte-llms.txt
- group: auth
  href: https://artifacts.apis.io/kompyte/security/kompyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kompyte-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kompyte/plans/kompyte-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kompyte-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kompyte/rate-limits/kompyte-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kompyte-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kompyte/lifecycle/kompyte-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kompyte-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kompyte/conformance/kompyte-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kompyte-conformance.yml
- group: design
  href: https://artifacts.apis.io/kompyte/components/kompyte-components.yml
  title: ''
  type: Components
  url: components/kompyte-components.yml
- group: commercial
  href: https://artifacts.apis.io/kompyte/terms/kompyte-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kompyte-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kompyte/eligibility/kompyte-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kompyte-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kompyte/data-license/kompyte-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kompyte-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Kompyte ships only an end-user SaaS product — its sole programmatic surface is the session-gated application backend at phi.kompyte.pro/api/, which returns HTTP 403 {"error":"LOGIN REQUIRED"} for every path including /api/openapi.json, and no plan tier, help-center article or sitemap URL offers API access to buy or documentation to read.
  evidence:
  - status: 403
    url: https://phi.kompyte.pro/api/openapi.json
  - status: 404
    url: https://www.kompyte.com/developers
  - status: 404
    url: https://phi.kompyte.pro/openapi.json
  - status: 404
    url: https://www.kompyte.com/.well-known/agent-card.json
  - status: 404
    url: https://github.com/kompyte
  - status: 200
    url: https://registry.npmjs.org/-/v1/search?text=kompyte
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Kompyte is a competitive intelligence and sales enablement platform sold as a Semrush product, and Adobe-owned since Adobe completed its acquisition of Semrush on 28 April 2026. It automates the tracking of competitors across their websites, pricing pages, product releases, content, ads, social channels and review sites. Captured changes are scored and summarized into AI-generated daily digests and continuously updated sales battlecards, so revenue teams can see what rivals changed and how to respond in live deals. Kompyte also supports win/loss capture and delivers intelligence into the tools sellers already use through CRM, chat, sales-enablement and file-storage integrations including Salesforce, HubSpot, Slack, Microsoft Teams, Highspot, Showpad, Guru, Gong, Trello, Google Drive and Microsoft OneDrive, and lets teams embed a hosted battlecard view into those tools with an iframe. Kompyte sells three contact-sales tiers with published product quotas and commits to a 99.9%
  uptime SLA, but publishes no public developer API, developer portal, API documentation, SDK, webhook catalog or agent surface; the application backend at phi.kompyte.pro/api/ answers HTTP 403 "LOGIN REQUIRED" to every anonymous request.
image: https://www.kompyte.com/hubfs/Kompyte_by-Semrush_Logo-Orange%26Black.png
layout: provider
modified: '2026-08-13'
name: Kompyte
nav: Providers
network: true
overview: 'Kompyte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Competitive Intelligence, Sales Enablement, Market Intelligence, and Battlecards.


  Kompyte''s developer surface includes engineering blog, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: Kompyte Plans Pricing
  plan_count: 3
  slug: kompyte-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Kompyte Rate Limits
  slug: kompyte-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.97
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 22.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kompyte/kompyte-2026-07-25T224143.png
security:
- kind: domain-security
  name: Kompyte Domain Security
  slug: kompyte-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kompyte
tags:
- Company
- Competitive Intelligence
- Sales Enablement
- Market Intelligence
- Battlecards
- Win-Loss Analysis
- Software-as-a-Service
- Marketing
website: https://kompyte.com
---
