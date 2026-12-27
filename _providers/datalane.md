---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: DataLane Agentic Access
  operation_count: 7
  slug: datalane-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.datalane.com
  baseurl_source: declared
  description: The Campaigns API from DataLane, for campaigns.
  name: DataLane Campaigns API
  slug: datalane-campaigns-api
- baseURL: https://api.datalane.com
  baseurl_source: declared
  description: The Organization API from DataLane, for organization.
  name: DataLane Organization API
  slug: datalane-organization-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/datalane/security/datalane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datalane-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/datalane/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
coverage:
  checked: '2026-11-30'
  detail: No machine‑readable API documentation or OpenAPI spec was found on the DataLane site.
  evidence:
  - status: 200
    url: https://www.datalane.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: DataLane provides go‑to‑market data for local businesses, offering a data graph that covers millions of SMB accounts across industries such as restaurants, franchises, beauty, healthcare, and home services. Their platform enables companies to accelerate customer acquisition with detailed contact information, market insights, and analytics tools. DataLane’s solutions include Deployed, Foundations, Research Agents, TAM, Franchise, and Contacts, all designed to power outbound sales and market research for small and medium enterprises.
layout: provider
modified: '2026-11-30'
name: DataLane
nav: Providers
network: true
overview: 'DataLane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Campaigns API and Organization API. Tagged areas include Data, Marketing, Small Business, Analytics, and Data-Graph.


  The DataLane catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: DataLane Plans Pricing
  plan_count: 14
  slug: datalane-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: DataLane API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: datalane-rules
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.31
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.5
    catalog_earned_first_party: 12.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 54.0
    developer_ergonomics: 1.7
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 25.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DataLane Authentication
  slug: datalane-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DataLane Domain Security
  slug: datalane-domain-security
  summary_line: TLSv1.3 · DMARC
slug: datalane
tags:
- Data
- Marketing
- Small Business
- Analytics
- Data-Graph
---
