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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/zoninga-com/plans/zoninga-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoninga-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zoninga-com/llms/zoninga-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoninga-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoninga-com/well-known/zoninga-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoninga-com-security.txt
- group: agent
  href: https://artifacts.apis.io/zoninga-com/well-known/zoninga-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoninga-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoninga-com/hosts/zoninga-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoninga-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://zoninga.com/security/
- group: start
  title: ''
  type: Login
  url: https://zoninga.com/accounts/login/
- group: auth
  href: https://artifacts.apis.io/zoninga-com/security/zoninga-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoninga-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoninga-com/security/zoninga-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoninga-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zoninga.com/
- group: company
  title: ''
  type: Blog
  url: https://zoninga.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://zoninga.com/subscription/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zoninga.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zoninga.com/terms/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://zoninga.com/mcp
  - status: 200
    url: https://zoninga.com/
  reason: partner-login
  state: gated
created: '2026-11-29'
description: Zoninga provides an AI‑powered money watchdog and debt‑payoff application. The platform monitors users’ financial accounts each morning, offers a free plan, and employs a nine‑strategy debt engine to create personalized payoff plans. It emphasizes privacy, never selling user data, and includes tools like a debt calculator and subscription pricing options.
image: https://zoninga.com/static/images/og-image.68ea14f743ce.png
layout: provider
modified: '2026-11-29'
name: Zoninga
nav: Providers
network: true
overview: 'Zoninga is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Artificial Intelligence, Personal Finance, and Debt Management.


  Zoninga''s developer surface includes engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Zoninga Plans Pricing
  plan_count: 2
  slug: zoninga-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 18.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zoninga Domain Security
  slug: zoninga-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoninga Vulnerability Disclosure
  slug: zoninga-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zoninga-com
tags:
- Company
- Finance
- Artificial Intelligence
- Personal Finance
- Debt Management
website: https://zoninga.com/
---
