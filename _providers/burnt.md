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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/burnt/hosts/burnt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/burnt-hosts.yml
- group: other
  href: https://artifacts.apis.io/burnt/vendors/burnt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/burnt-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getburnt.ai/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.getburnt.ai/blog/introducing-into-the-fire
- group: auth
  href: https://artifacts.apis.io/burnt/security/burnt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/burnt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getburnt.ai/
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.getburnt.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Burnt provides AI agents for foodservice distributors, automating back‑office tasks such as customer service, procurement, and credit control. Built by fourth‑generation food operators, the platform leverages large language models to streamline operations, reduce manual effort, and improve decision‑making across the supply chain. The company aims to modernize the food distribution industry with intelligent automation and data‑driven insights.
image: https://cdn.prod.website-files.com/693acaccdd35e920fa3166f6/6956a22338fb82358c22b6da_9153a38889fb8aadb809b80d43e10f40_Open%20Graph.jpg
layout: provider
modified: '2026-12-13'
name: Burnt
nav: Providers
network: true
overview: 'Burnt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Food Service, Automation, and Distribution.


  Burnt''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Burnt Domain Security
  slug: burnt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: burnt
tags:
- Company
- Artificial Intelligence
- Food Service
- Automation
- Distribution
- Software-as-a-Service
website: https://getburnt.ai/
---
