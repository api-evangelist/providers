---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
- group: other
  href: https://artifacts.apis.io/phases/hosts/phases-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phases-hosts.yml
- group: other
  href: https://artifacts.apis.io/phases/vendors/phases-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phases-vendors.yml
- group: auth
  href: https://artifacts.apis.io/phases/security/phases-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phases-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phases.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/phases-ai
- group: operate
  title: ''
  type: Contact
  url: https://calendar.app.google/wa2RgdDiRP7rvtCv6
coverage:
  checked: '2026-12-23'
  detail: phases.ai is a single-page marketing site for managed robot arms in electronics assembly (sitemap lists only the homepage, llms.txt 404, /mcp 403 on the edge, api.phases.ai does not resolve) whose only call to action is a sales calendar booking; the github.com/phases org belongs to an unrelated 2012 phases.io account.
  evidence:
  - status: 200
    url: https://phases.ai/
  - status: 200
    url: https://phases.ai/sitemap.xml
  - status: 404
    url: https://phases.ai/llms.txt
  - status: 403
    url: https://phases.ai/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Phases is a Y Combinator-backed robotics company that deploys robot arms on electronics assembly floors to handle high-mix work such as enclosures, sub-assemblies, wire harnesses and connectors, offered as a managed service with usage-based pricing. Its public presence is a single marketing page with a contact calendar; it publishes no developer program, API, SDK or documentation.
image: https://phases.ai/assets/hero-station.webp
layout: provider
modified: '2026-12-23'
name: Phases
nav: Providers
network: true
overview: Phases is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Electronics Assembly, Manufacturing, and Automation.
plans:
- name: Phases Plans Pricing
  plan_count: 0
  slug: phases-plans-pricing
random_paper: 4
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.4
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phases Domain Security
  slug: phases-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: phases
tags:
- Company
- Robotics
- Electronics Assembly
- Manufacturing
- Automation
- Industrial Robots
website: https://phases.ai
---
