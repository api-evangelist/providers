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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 7.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Solinftec provides AI and SaaS solutions for agribusiness, but no public machine‑readable API specification was found.
  name: Solinftec API
  slug: solinftec-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/solinftec/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/solinftec/well-known/solinftec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solinftec-well-known.yml
- group: other
  href: https://artifacts.apis.io/solinftec/hosts/solinftec-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solinftec-hosts.yml
- group: other
  href: https://artifacts.apis.io/solinftec/vendors/solinftec-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solinftec-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solinftec.com/en-us/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.solinftec.com/en-us/news/
- group: company
  title: ''
  type: Blog
  url: https://www.solinftec.com/en-us/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solinftec
- group: auth
  href: https://artifacts.apis.io/solinftec/security/solinftec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solinftec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solinftec.com
coverage:
  checked: '2026-12-22'
  detail: Documentation is publicly reachable but provides only a JavaScript shell with no OpenAPI or other spec.
  evidence:
  - status: 200
    url: https://dashboard.solinftec.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Solinftec is a global leader in AI and SaaS for agribusiness, founded in 2007. It provides digital intelligence platforms for agriculture, managing millions of acres across Brazil, the United States, Canada and other countries. The company offers solutions such as the ALICE AI platform, Solix robotics, and sustainability tools, serving over 395 clients in more than 11 countries.
image: https://www.solinftec.com/wp-content/uploads/2026/12/mosaico-hero-1136.webp
layout: provider
modified: '2026-12-22'
name: Solinftec
nav: Providers
network: true
overview: 'Solinftec is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agronomy, AgTech, AI Platform, Farm Management, and Agricultural Intelligence.


  Solinftec''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 9.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Solinftec Domain Security
  slug: solinftec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: solinftec
tags:
- Agronomy
- AgTech
- AI Platform
- Farm Management
- Agricultural Intelligence
- Sustainability
website: https://www.solinftec.com
---
