---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  url: https://www.flossy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.flossy.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flossy.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flossy.com/privacy
- group: start
  title: ''
  type: Login
  url: https://hq.flossy.com/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@flossy.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flossy/
- group: company
  title: ''
  type: Careers
  url: https://flossy.breezy.hr/
- group: design
  href: https://artifacts.apis.io/flossy/components/flossy-components.yml
  title: ''
  type: Components
  url: components/flossy-components.yml
- group: auth
  href: https://artifacts.apis.io/flossy/security/flossy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flossy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/flossy/plans/flossy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flossy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flossy/rate-limits/flossy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flossy-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/flossy/llms/flossy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flossy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/flossy/terms/flossy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flossy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flossy/privacy/flossy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flossy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flossy/eligibility/flossy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flossy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flossy/data-license/flossy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flossy-data-license.yml
coverage:
  checked: '2026-08-16'
  detail: 'Flossy ships AI agents only as an end-user product for practices — there is no developer portal, API reference or spec anywhere on its surface: /developers, /developer, /api and /docs all 404, developer.flossy.com and docs.flossy.com do not resolve, api.flossy.com is a dangling CNAME to a Heroku Private Space with no public A record, and the one live API host (scheduler-api.flossy.com) answers 200 on its root but 404s every OpenAPI/Swagger/docs path and requires an x-api-key.'
  evidence:
  - status: 404
    url: https://www.flossy.com/developers
  - status: 404
    url: https://www.flossy.com/docs
  - status: 404
    url: https://scheduler-api.flossy.com/openapi.json
  - status: 404
    url: https://www.flossy.com/.well-known/agent-card.json
  - status: 200
    url: https://hq.flossy.com/fiona-widget.js
  reason: no-developer-program
  state: none
created: '2026-08-16'
description: 'Flossy is a Santa Monica, California healthcare technology company that builds AI agents ("AI coworkers") for dental practices, veterinary clinics and med spas. Its named agents cover front-office and revenue-cycle work: Fiona handles inbound and outbound patient communication and scheduling across phone, SMS and web chat; Betsy scores call-center quality and marketing performance; Michael captures insurance, verifies benefits and surfaces billing insights; and Reid forecasts revenue and optimizes schedule capacity and staffing. FlossyHQ is the operator console the practice works in, and Agent Builder lets practices assemble custom agents. Founded in 2020 by Miles Beckett and Steve Seigel, Flossy began as a pay-as-you-go dental care marketplace and has since repositioned around agentic automation for practice operations. Flossy publishes no public developer program, API reference or machine-readable specification; the one publicly reachable first-party integration surface is
  the embeddable Fiona web-chat widget.'
image: https://cdn.prod.website-files.com/5fdcd779f4e21f75c74a0997/67cb891c40136f07a823f79b_og-flossy.png
layout: provider
modified: '2026-08-16'
name: Flossy
nav: Providers
network: true
overview: 'Flossy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Healthcare, and Dental.


  Flossy''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: Flossy Plans Pricing
  plan_count: 0
  slug: flossy-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Flossy Rate Limits
  slug: flossy-rate-limits
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.46
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flossy/flossy-2026-09-02T145525.png
security:
- kind: domain-security
  name: Flossy Domain Security
  slug: flossy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flossy
tags:
- Company
- Artificial Intelligence
- AI Agents
- Healthcare
- Dental
- Veterinary
- Scheduling
- Voice
- Practice Management
- Revenue Cycle
website: https://www.flossy.com/
---
