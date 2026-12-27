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
- group: company
  title: ''
  type: Website
  url: https://www.prometheus.ai/
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/project-prometheus_stock/
- group: auth
  href: https://artifacts.apis.io/project-prometheus/security/project-prometheus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/project-prometheus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/project-prometheus/llms/project-prometheus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/project-prometheus-llms.txt
created: '2026-08-02'
description: 'Prometheus (announced in November 2025 as Project Prometheus) is a San Francisco based artificial intelligence company co-founded by Jeff Bezos and Vik Bajaj, who serve as co-CEOs. The company builds what it calls an "artificial general engineer" — physical-AI models intended to automate the design, simulation and manufacture of complex physical systems across computing, aerospace, automotive production and drug development, learning from real-world trial and error rather than from text corpora alone. It launched with roughly $6.2B in funding and raised a ~$12B Series B in June 2026 at a reported $41B valuation, backed by Bezos, ARCH Venture Partners, JPMorgan Chase, Goldman Sachs and BlackRock, with offices in San Francisco, London and Zurich. As of August 2026 the company remains in stealth: prometheus.ai is served entirely behind a Vercel bot challenge, and no public developer portal, documentation, API, first-party GitHub organization, package or machine-readable contract
  could be located.'
layout: provider
modified: '2026-08-02'
name: Project Prometheus
nav: Providers
network: true
overview: Project Prometheus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Physical AI, Machine Learning, and Manufacturing.
random_paper: 24
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/project-prometheus/project-prometheus-2026-10-11T192058.png
security:
- kind: domain-security
  name: Project Prometheus Domain Security
  slug: project-prometheus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: project-prometheus
tags:
- Company
- Artificial Intelligence
- Physical AI
- Machine Learning
- Manufacturing
- Aerospace
- Engineering
- Stealth
website: https://www.prometheus.ai/
---
