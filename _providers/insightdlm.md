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
  href: https://artifacts.apis.io/insightdlm/hosts/insightdlm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insightdlm-hosts.yml
- group: other
  href: https://artifacts.apis.io/insightdlm/vendors/insightdlm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insightdlm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/insightdlm/security/insightdlm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insightdlm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insightdlm.com/
- group: operate
  title: ''
  type: Contact
  url: https://insightdlm.com/contact.html
- group: company
  title: ''
  type: About
  url: https://insightdlm.com/about.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insightdlm.com/privacy-policy.html
- group: other
  href: https://artifacts.apis.io/insightdlm/privacy/insightdlm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insightdlm-privacy-policy.yml
coverage:
  checked: '2026-10-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found after probing known API host endpoints.
  evidence:
  - status: 0
    url: https://api.insightdlm.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-17'
description: Insightprompts, operating as InsightDLM, provides an end‑to‑end framework for building domain‑specific fine‑tuned language models across verticals such as insurance, retail, banking, healthcare, legal, manufacturing and more. The platform curates enterprise data, generates high‑quality training sets, fine‑tunes both small and large models, evaluates them rigorously, and deploys them securely within an organization. It offers connectors to common data sources, robust data processing, and tools for monitoring model drift and cost.
layout: provider
modified: '2026-10-17'
name: Insightprompts
nav: Providers
network: true
overview: Insightprompts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Data Processing, and Vertical Solutions.
random_paper: 35
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 15.1
      score: 3.4
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insightdlm/insightdlm-2026-11-03T133828.png
security:
- kind: domain-security
  name: Insightprompts Domain Security
  slug: insightdlm-domain-security
  summary_line: TLSv1.3
slug: insightdlm
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Data Processing
- Vertical Solutions
- Enterprise
website: https://insightdlm.com/
---
