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
  href: https://artifacts.apis.io/entefy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/entefy/hosts/entefy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entefy-hosts.yml
- group: other
  href: https://artifacts.apis.io/entefy/vendors/entefy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entefy-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Entefy
- group: auth
  href: https://artifacts.apis.io/entefy/security/entefy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entefy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.entefy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.entefy.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.entefy.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.entefy.com/terms/
- group: company
  title: ''
  type: Newsroom
  url: https://www.entefy.com/newsroom/
- group: company
  title: ''
  type: Careers
  url: https://www.entefy.com/careers/
- group: operate
  title: ''
  type: Support
  url: https://www.entefy.com/contact/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.entefy.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Entefy provides an AI‑driven automation platform that combines a five‑layer architecture, the Entefy App Framework, and the Mimi AI Engine to deliver enterprise‑grade solutions such as digital supply chain, credit‑risk decisioning, data‑science automation, and industry‑specific AI services. The company showcases its technology stack, patents, and case studies across sectors, offering a developer portal, documentation, and resources for integration and partnership.
layout: provider
modified: '2026-12-01'
name: Entefy
nav: Providers
network: true
overview: 'Entefy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Platform, Enterprise, and Integration.


  Entefy''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entefy Domain Security
  slug: entefy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: entefy
tags:
- Artificial Intelligence
- Automation
- Platform
- Enterprise
- Integration
website: https://www.entefy.com/
---
