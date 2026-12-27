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
- group: build
  href: https://artifacts.apis.io/volcanodog-com/integrations/volcanodog-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/volcanodog-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/volcanodog-com/llms/volcanodog-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volcanodog-com-llms.txt
- group: other
  href: https://artifacts.apis.io/volcanodog-com/hosts/volcanodog-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/volcanodog-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/volcanodog-com/vendors/volcanodog-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/volcanodog-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/volcanodog-com/security/volcanodog-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volcanodog-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://volcanodog.com/
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI or other machine-readable contract found on volcanodog.com despite public website.
  evidence:
  - status: 404
    url: https://volcanodog.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Volcano Dog provides a social media stock sentiment scanner, aggregating real‑time posts from platforms like Twitter, Reddit, and StockTwits to gauge market mood. The service offers dashboards, alerts, and API endpoints for developers to integrate sentiment data into trading algorithms, research tools, or portfolio management systems. By analyzing keywords, hashtags, and user influence scores, Volcano Dog helps users identify emerging trends and potential market moves.
layout: provider
modified: '2026-11-29'
name: Volcano Dog
nav: Providers
network: true
overview: Volcano Dog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Stock-Scanner, Social Media, Sentiment Analysis, and Fintech.
random_paper: 32
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 2.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Volcano Dog Domain Security
  slug: volcanodog-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: volcanodog-com
tags:
- Stock-Scanner
- Social Media
- Sentiment Analysis
- Fintech
website: https://volcanodog.com/
---
