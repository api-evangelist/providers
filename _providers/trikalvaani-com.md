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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trikalvaani-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/trikalvaani-com/plans/trikalvaani-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trikalvaani-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trikalvaani-com/llms/trikalvaani-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trikalvaani-com-llms.txt
- group: other
  href: https://artifacts.apis.io/trikalvaani-com/hosts/trikalvaani-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trikalvaani-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trikalvaani-com/vendors/trikalvaani-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trikalvaani-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trikalvaani.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trikalvaani.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://trikalvaani.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://trikalvaani.com/blog
- group: auth
  href: https://artifacts.apis.io/trikalvaani-com/security/trikalvaani-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trikalvaani-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trikalvaani.com/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on the provider's site.
  evidence:
  - status: 200
    url: https://trikalvaani.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Trikaal Vaani provides free Kundli and AI-powered Vedic astrology services. The platform offers a wide range of tools such as personalized birth charts, marriage compatibility, career guidance, and various astrological calculators. Leveraging the Swiss Ephemeris and modern AI, it delivers accurate predictions and insights without requiring user registration. The site includes extensive calculators, blog articles, and services aimed at helping users understand their life events through traditional Vedic wisdom combined with technology.
image: https://trikalvaani.com/og-default.jpg
layout: provider
modified: '2026-11-26'
name: Trikaal Vaani
nav: Providers
network: true
overview: 'Trikaal Vaani is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, Vedic, Artificial Intelligence, and Kundli.


  Trikaal Vaani''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Trikaal Vaani Plans Pricing
  plan_count: 8
  slug: trikalvaani-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trikaal Vaani Domain Security
  slug: trikalvaani-com-domain-security
  summary_line: TLSv1.3
slug: trikalvaani-com
tags:
- Astrology
- Vedic
- Artificial Intelligence
- Kundli
website: https://trikalvaani.com/
---
