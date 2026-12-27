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
- group: agent
  href: https://artifacts.apis.io/datashapesai/llms/datashapesai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datashapesai-llms.txt
- group: other
  href: https://artifacts.apis.io/datashapesai/hosts/datashapesai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datashapesai-hosts.yml
- group: other
  href: https://artifacts.apis.io/datashapesai/vendors/datashapesai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datashapesai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datashapesai.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://datashapesai.com/news/datashapes-ai-to-showcase-globaledge-at-sof-week-2025/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datashapesai
- group: auth
  href: https://artifacts.apis.io/datashapesai/security/datashapesai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datashapesai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datashapesai.com/
- group: other
  href: https://artifacts.apis.io/datashapesai/privacy/datashapesai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datashapesai-privacy-policy.yml
coverage:
  checked: '2026-10-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 0
    url: https://api.datashapesai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-22'
description: DataShapes AI provides edge-native electromagnetic spectrum monitoring and AI-driven signal classification solutions for defense and security. Their platform enables real-time detection, classification, and response to RF threats directly at the tactical edge, reducing latency and eliminating the need to transmit raw data to the cloud. Built by warfighters for warfighters, DataShapes AI combines advanced RF hardware with machine learning to create custom signal libraries in seconds and deliver actionable alerts in mission.
layout: provider
modified: '2026-10-22'
name: DataShapesAI
nav: Providers
network: true
overview: DataShapesAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Artificial Intelligence, RF, and Edge Computing.
random_paper: 16
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 10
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
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datashapesai/datashapesai-2026-11-03T130251.png
security:
- kind: domain-security
  name: DataShapesAI Domain Security
  slug: datashapesai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: datashapesai
tags:
- Company
- Defense
- Artificial Intelligence
- RF
- Edge Computing
website: https://datashapesai.com/
---
