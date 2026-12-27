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
  href: https://artifacts.apis.io/clarios/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/clarios/hosts/clarios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clarios-hosts.yml
- group: other
  href: https://artifacts.apis.io/clarios/vendors/clarios-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clarios-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clarios.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.clarios.com/insights/news
- group: company
  title: ''
  type: Blog
  url: https://www.clarios.com/insights/blog
- group: auth
  href: https://artifacts.apis.io/clarios/security/clarios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clarios.com
coverage:
  checked: '2026-12-13'
  detail: Clarios manufactures batteries and does not provide a public developer API.
  evidence:
  - status: 200
    url: https://clarios.com
  reason: not-a-software-company
  state: none
created: '2026-12-13'
description: Clarios is a global leader in advanced energy storage solutions, designing and manufacturing automotive and industrial batteries, including flooded, AGM, lithium‑ion, supercapacitor, and sodium‑ion technologies. The company focuses on sustainability, circular economy initiatives, and connected services, serving automotive manufacturers, aftermarket, and industrial markets worldwide.
layout: provider
modified: '2026-12-13'
name: Clarios
nav: Providers
network: true
overview: 'Clarios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Batteries, Automotive, Sustainability, and Industrial.


  Clarios'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 8.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 7.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clarios Domain Security
  slug: clarios-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clarios
tags:
- Energy
- Batteries
- Automotive
- Sustainability
- Industrial
website: https://clarios.com
---
