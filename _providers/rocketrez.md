---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rocketrez/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rocketrez/llms/rocketrez-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rocketrez-llms.txt
- group: other
  href: https://artifacts.apis.io/rocketrez/hosts/rocketrez-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rocketrez-hosts.yml
- group: other
  href: https://artifacts.apis.io/rocketrez/vendors/rocketrez-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rocketrez-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.rocketrez.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rocketrez.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rocketrez.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.rocketrez.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.rocketrez.com/category/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rocketrez.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.rocketrez.com/blog
- group: auth
  href: https://artifacts.apis.io/rocketrez/security/rocketrez-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocketrez-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rocketrez.com
coverage:
  checked: '2026-12-20'
  detail: API documentation page renders as a JavaScript-driven site with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://www.rocketrez.com/platform/api-access
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: RocketRez provides an attraction ticketing and revenue platform that integrates ticketing, point‑of‑sale, inventory, event management, retail, dining, staffing, reporting, and API access. The solution serves amusement parks, water parks, zoos, museums, and other attractions, offering dynamic pricing, memberships, photo systems, OTA connections, and omnichannel sales. It emphasizes data insights, Power BI integration, and customizable checkout to help venues maximize revenue and improve guest experiences.
image: https://cdn.prod.website-files.com/6241bfd66a56ec4adc45e77e/67f57d3fcfb2609616652828_RocketRez_opengraph.webp
layout: provider
modified: '2026-12-20'
name: Rocketrez
nav: Providers
network: true
overview: 'Rocketrez is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ticketing, Attractions, Revenue, and Platform.


  Rocketrez''s developer surface includes signup flow, pricing, getting-started guide, engineering blog, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 14.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rocketrez Domain Security
  slug: rocketrez-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rocketrez
tags:
- Ticketing
- Attractions
- Revenue
- Platform
website: https://www.rocketrez.com
---
