---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  href: https://artifacts.apis.io/sealscrafter-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sealscrafter-com/llms/sealscrafter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sealscrafter-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sealscrafter-com/hosts/sealscrafter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sealscrafter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sealscrafter-com/vendors/sealscrafter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sealscrafter-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sealscrafter-com/security/sealscrafter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sealscrafter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sealscrafter.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sealscrafter.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.sealscrafter.com/terms
- group: company
  title: ''
  type: About
  url: https://www.sealscrafter.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.sealscrafter.com/contact
coverage:
  checked: '2026-11-24'
  detail: SealsCrafter provides a free browser‑based seal generator with no API surface.
  evidence:
  - status: 200
    url: https://sealscrafter.com/
  reason: not-a-software-company
  state: none
created: '2026-11-23'
description: SealsCrafter provides a free online tool that generates Chinese name seals from English names. It converts the input into authentic seal script characters, offering options for ink wear and seal shape. The service runs entirely in the browser, ensuring user privacy with no accounts or paywalls. It is funded by advertising and includes detailed explanations of character meanings, font licensing, and a curated name library.
image: https://www.sealscrafter.com/og.png
layout: provider
modified: '2026-11-23'
name: SealsCrafter
nav: Providers
network: true
overview: SealsCrafter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chinese, Name Generator, and Advertising.
random_paper: 3
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SealsCrafter Domain Security
  slug: sealscrafter-com-domain-security
  summary_line: TLSv1.3
slug: sealscrafter-com
tags:
- Company
- Chinese
- Name Generator
- Advertising
website: https://www.sealscrafter.com/
---
