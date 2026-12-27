---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/theseus-robotics/plans/theseus-robotics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theseus-robotics-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/theseus-robotics/llms/theseus-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theseus-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/theseus-robotics/hosts/theseus-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theseus-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/theseus-robotics/vendors/theseus-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theseus-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/theseus-robotics/security/theseus-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theseus-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theseus.bot/
- group: operate
  title: ''
  type: Support
  url: https://theseus.bot/contact
- group: company
  title: ''
  type: Careers
  url: https://theseus.bot/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theseus.bot/privacy
- group: other
  title: ''
  type: Imprint
  url: https://theseus.bot/imprint
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/theseus-robot
coverage:
  checked: '2026-12-24'
  detail: theseus.bot is a marketing site for the Theo grocery-store robot (sold as Robotics-as-a-Service via in-person demos); its sitemap and llms.txt list only home, contact, careers, privacy and imprint pages, /docs and /developers 404, no contract was found on theseus.bot or api.theseus.bot, and the Theseus-Robotics GitHub org holds only forks of third-party mlop tooling.
  evidence:
  - status: 200
    url: https://theseus.bot/
  - status: 200
    url: https://theseus.bot/llms.txt
  - status: 200
    url: https://theseus.bot/sitemap.xml
  - status: 404
    url: https://theseus.bot/docs
  - status: 404
    url: https://theseus.bot/developers
  - status: 200
    url: https://github.com/theseus-robotics
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Theseus Robotics (Theseus Robotics Group AG, Zürich, Switzerland; backed by Y Combinator) builds Theo, a two-armed wheeled humanoid robot for grocery stores. Working overnight while the store is closed, Theo restocks shelves from the stockroom, picks online grocery orders, scans shelves for gaps, misplaced products and wrong price labels, and checks expiry dates, with deployments in Zürich and San Francisco. The company publishes no public API or developer documentation.
image: https://theseus.bot/og-image.png?v=2026-11-19
layout: provider
modified: '2026-12-24'
name: Theseus Robotics
nav: Providers
network: true
overview: 'Theseus Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Humanoid Robots, Retail Automation, and Grocery.


  Theseus Robotics'' developer surface includes support and 10 more developer resources.'
plans:
- name: Theseus Robotics Plans Pricing
  plan_count: 1
  slug: theseus-robotics-plans-pricing
random_paper: 3
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 11.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theseus Robotics Domain Security
  slug: theseus-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theseus-robotics
tags:
- Company
- Robotics
- Humanoid Robots
- Retail Automation
- Grocery
- Artificial Intelligence
- Y Combinator
website: https://theseus.bot/
---
