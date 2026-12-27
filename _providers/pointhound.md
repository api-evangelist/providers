---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pointhound/plans/pointhound-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pointhound-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pointhound/llms/pointhound-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pointhound-llms.txt
- group: other
  href: https://artifacts.apis.io/pointhound/hosts/pointhound-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pointhound-hosts.yml
- group: other
  href: https://artifacts.apis.io/pointhound/vendors/pointhound-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pointhound-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.pointhound.com
- group: auth
  href: https://artifacts.apis.io/pointhound/security/pointhound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pointhound-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.pointhound.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pointhound.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pointhound.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.pointhound.com/signup
- group: operate
  title: ''
  type: Support
  url: https://www.pointhound.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pointhound.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pointhound
coverage:
  checked: '2026-12-23'
  detail: Pointhound's own llms.txt indexes only consumer pages (search, alerts, deal emails, cards, FAQ); /api and /developers return 404 and no docs or API host resolves.
  evidence:
  - status: 200
    url: https://www.pointhound.com/llms.txt
  - status: 404
    url: https://www.pointhound.com/developers
  - status: 404
    url: https://www.pointhound.com/api
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pointhound, Inc. is a Y Combinator-backed consumer travel service that helps travelers book business and first class flights with credit card points and miles. It offers a free points-based flight search across many airlines, personalized deal emails, premium flight alerts, a points 101 guide, credit card comparisons and a concierge booking service. Pointhound publishes no public developer API, API documentation or machine-readable contract; its llms.txt indexes consumer product pages only.
image: https://www.pointhound.com/apple-touch-icon.png
layout: provider
modified: '2026-12-23'
name: Pointhound
nav: Providers
network: true
overview: 'Pointhound is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Flights, Loyalty Programs, and Credit Card Points.


  Pointhound''s developer surface includes engineering blog, signup flow, support, pricing, and 9 more developer resources.'
plans:
- name: Pointhound Plans Pricing
  plan_count: 2
  slug: pointhound-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Pointhound Rate Limits
  slug: pointhound-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pointhound Domain Security
  slug: pointhound-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pointhound
tags:
- Company
- Travel
- Flights
- Loyalty Programs
- Credit Card Points
- Consumer
website: https://www.pointhound.com
---
