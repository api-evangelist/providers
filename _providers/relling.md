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
- group: design
  href: https://artifacts.apis.io/relling/conformance/relling-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relling-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relling/llms/relling-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relling-llms.txt
- group: other
  href: https://artifacts.apis.io/relling/hosts/relling-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/relling-hosts.yml
- group: other
  href: https://artifacts.apis.io/relling/vendors/relling-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/relling-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://rellingsystems.com/
- group: auth
  href: https://artifacts.apis.io/relling/security/relling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relling-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://rellingsystems.com/resources/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://rellingsystems.com/feed.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rellingsystems.com/resources/privacy
- group: operate
  title: ''
  type: Contact
  url: https://rellingsystems.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rellingsystems
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/Relling
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://rellingsystems.com/resources/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rellingsystems.com/resources/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://rellingsystems.com/instant-quote
coverage:
  checked: '2026-12-23'
  detail: Relling sells turnkey on-premise robot workcells; rellingsystems.com (relling.co redirects there) and its llms.txt index list marketing, research and blog pages only, its integration page describes plant-floor OPC UA/fieldbus/MES interfaces rather than a public API, and its GitHub org holds only forks.
  evidence:
  - status: 200
    url: https://relling.co
  - status: 200
    url: https://rellingsystems.com/llms.txt
  - status: 200
    url: https://rellingsystems.com/capabilities/integration
  - status: 200
    url: https://github.com/rellingsystems
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Relling (Relling Systems, YC S25) is a San Francisco company that builds and deploys turnkey AI robot workcells for contact-rich, high-mix manufacturing on the American factory floor: assembly, finishing and deburring, kitting, machine-vision inspection and bin picking. Cells are scoped, pre-built and qualified off-site, then integrated with line PLCs over EtherNet/IP, PROFINET or Modbus TCP, expose state and telemetry over OPC UA, and exchange jobs with MES/ERP. Relling publishes no public developer API; its web presence is marketing, research and a sourced blog on robot deployment and automation economics.'
image: https://rellingsystems.com/assets/img/og/home.jpg
layout: provider
modified: '2026-12-23'
name: Relling
nav: Providers
network: true
overview: 'Relling is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Manufacturing, Industrial Automation, and Physical AI.


  Relling''s developer surface includes engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Relling Plans Pricing
  plan_count: 0
  slug: relling-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 12.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relling Domain Security
  slug: relling-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: relling
tags:
- Company
- Robotics
- Manufacturing
- Industrial Automation
- Physical AI
- Machine Vision
website: https://rellingsystems.com/
---
