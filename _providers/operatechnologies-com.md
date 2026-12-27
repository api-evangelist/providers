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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://operatechnologies.com/security
- group: auth
  href: https://artifacts.apis.io/operatechnologies-com/security/operatechnologies-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/operatechnologies-com-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://operatechnologies.com/security#disclosure
- group: agent
  href: https://artifacts.apis.io/operatechnologies-com/llms/operatechnologies-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/operatechnologies-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/operatechnologies-com/well-known/operatechnologies-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/operatechnologies-com-security.txt
- group: agent
  href: https://artifacts.apis.io/operatechnologies-com/well-known/operatechnologies-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/operatechnologies-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/operatechnologies-com/hosts/operatechnologies-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/operatechnologies-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/operatechnologies-com/vendors/operatechnologies-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/operatechnologies-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/operatechnologies-com/security/operatechnologies-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/operatechnologies-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/operatechnologies-com/security/operatechnologies-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/operatechnologies-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://operatechnologies.com
- group: other
  title: ''
  type: Subprocessors
  url: https://operatechnologies.com/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://operatechnologies.com/security
- group: other
  title: ''
  type: DataResidency
  url: https://operatechnologies.com/security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opera-yc-f26
coverage:
  checked: '2026-12-23'
  detail: OpEra sells forward-deployed optimization engagements run as single-tenant customer apps on Fly.io; its own llms.txt, sitemap and security page name no API, docs or developer program, and /docs, /api and /openapi.json return the same 5,332-byte SPA shell as every other path.
  evidence:
  - status: 200
    url: https://operatechnologies.com/llms.txt
  - status: 200
    url: https://operatechnologies.com/sitemap.xml
  - status: 200
    url: https://operatechnologies.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'OpEra (Opera Technologies Inc.) builds AI-assisted optimization software for logistics and supply chain operations: delivery routing and load planning, order allocation, production scheduling, workforce scheduling, and inventory and sales planning. It models a client''s planning decision on its own data, replays it against history, pilots it, and deploys each customer as a single-tenant application. Founded by MIT Operations Research Center graduates and backed by Y Combinator. It publishes no public API or developer program.'
image: https://operatechnologies.com/og-v3.jpg
layout: provider
modified: '2026-12-23'
name: OpEra
nav: Providers
network: true
overview: OpEra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Optimization, Operations Research, Logistics, and Supply Chain.
plans:
- name: OpEra Plans Pricing
  plan_count: 0
  slug: operatechnologies-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: OpEra Rate Limits
  slug: operatechnologies-com-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpEra Domain Security
  slug: operatechnologies-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpEra Vulnerability Disclosure
  slug: operatechnologies-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: OpEra Trust Center
  slug: operatechnologies-com-trust-center
  summary_line: trust center published
slug: operatechnologies-com
tags:
- Company
- Optimization
- Operations Research
- Logistics
- Supply Chain
- Scheduling
- Routing
- Artificial Intelligence
website: https://operatechnologies.com
---
