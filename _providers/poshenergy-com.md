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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/poshenergy-com/llms/poshenergy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poshenergy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/poshenergy-com/hosts/poshenergy-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poshenergy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/poshenergy-com/vendors/poshenergy-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poshenergy-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/poshenergy-com/security/poshenergy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poshenergy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.poshenergy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://poshfrontier.com/privacy-cookies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/poshenergy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://poshfrontier.com/privacy-cookies
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://poshfrontier.com/privacy-cookies
coverage:
  checked: '2026-12-23'
  detail: Posh Energy sells data-center development and battery storage hardware through project consultations; poshfrontier.com (where www.poshenergy.com redirects) and its sitemap and llms.txt list no developer docs or API, and its Energy Management Cloud is described only as a proprietary monitoring platform.
  evidence:
  - status: 200
    url: https://www.poshenergy.com
  - status: 200
    url: https://poshfrontier.com/llms.txt
  - status: 200
    url: https://poshfrontier.com/sitemap.xml
  - status: 200
    url: https://poshfrontier.com/technology/energy-management-cloud
  - status: 404
    url: https://poshfrontier.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Posh Energy (POSH) is a Hayward, California company that develops AI data-center projects around existing electrical infrastructure, combining site development, on-site generation, battery energy storage and AI-driven energy dispatch. It builds modular, factory-built data centers in containers, commercial and industrial battery storage systems, a Power Monitoring Node and an Energy Management Cloud for monitoring and optimizing storage. Backed by Y Combinator. Its former domain poshenergy.com now redirects to poshfrontier.com; no public API or developer program is published.
image: https://cdn.ploy.ai/970ebe8b-0504-4700-83e8-99dba8601ea9/user/8a7c7c87-a3d03de6c4b9fd5bd55098c90b82a71c-2.webp
layout: provider
modified: '2026-12-23'
name: Posh Energy
nav: Providers
network: true
overview: Posh Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Battery Storage, Data Center, and Energy Management.
plans:
- name: Posh Energy Plans Pricing
  plan_count: 0
  slug: poshenergy-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Posh Energy Rate Limits
  slug: poshenergy-com-rate-limits
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 13.2
      score: 10.3
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Posh Energy Domain Security
  slug: poshenergy-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: poshenergy-com
tags:
- Company
- Energy
- Battery Storage
- Data Center
- Energy Management
- Distributed Energy
- Hardware
website: https://www.poshenergy.com
---
