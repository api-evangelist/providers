---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/verityskills-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/verityskills-com/plans/verityskills-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verityskills-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/verityskills-com/security/verityskills-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verityskills-com-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/verityskills-com/llms/verityskills-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verityskills-com-llms.txt
- group: other
  href: https://artifacts.apis.io/verityskills-com/hosts/verityskills-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verityskills-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/verityskills-com/vendors/verityskills-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verityskills-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://verityskills.com/login
- group: company
  title: ''
  type: Website
  url: https://verityskills.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://verityskills.com/signup
- group: operate
  title: ''
  type: Support
  url: https://verityskills.com/contact
- group: company
  title: ''
  type: Blog
  url: https://verityskills.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verityskills.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verityskills.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://verityskills.com/pricing
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider's API reference URL.
  evidence:
  - status: 404
    url: https://verityskills.com/api/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Verity provides real‑time market disinformation alerts, scanning social media, news and financial data every 15 minutes to detect coordinated campaigns that could affect stock and crypto prices. The platform offers free trials, customizable alerts, and tools for funds and individual investors to mitigate fraud and exit‑liquidity risks. By leveraging AI‑driven analysis, Verity helps users stay ahead of market manipulation and protect their portfolios.
image: https://verityskills.com/opengraph-image?016799cc661bc693
layout: provider
modified: '2026-11-27'
name: Verity
nav: Providers
network: true
overview: 'Verity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Market Disinformation, Real-time Alerts, Social Media Monitoring, Trading Intelligence, and Fund Compliance.


  Verity''s developer surface includes getting-started guide, support, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Verity Plans Pricing
  plan_count: 1
  slug: verityskills-com-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    mcp: derived
    skills: unknown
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
security:
- kind: domain-security
  name: Verity Domain Security
  slug: verityskills-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: verityskills-com
tags:
- Market Disinformation
- Real-time Alerts
- Social Media Monitoring
- Trading Intelligence
- Fund Compliance
website: https://verityskills.com/
---
