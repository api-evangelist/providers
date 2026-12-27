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
  band: agent-aware
  dimensions:
    agent_card: conformant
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aidatatools-dev/llms/aidatatools-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aidatatools-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/aidatatools-dev/a2a/aidatatools-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aidatatools-dev-a2a.yml
- group: other
  href: https://artifacts.apis.io/aidatatools-dev/hosts/aidatatools-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aidatatools-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/aidatatools-dev/vendors/aidatatools-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aidatatools-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aidatatools-dev/security/aidatatools-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aidatatools-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aidatatools.dev/
coverage:
  checked: '2026-11-01'
  detail: OpenAPI file at https://www.aidatatools.dev/openapi.json is a redirect to a spec for a different product, so no owned contract found.
  evidence:
  - status: 308
    url: https://www.aidatatools.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Aidatatools provides a deterministic data‑reliability gate for AI agents and applications. By accepting JSON datasets, it returns a clear verdict—RELIABLE, USABLE_WITH_CLEANING, or UNRELIABLE—along with a 0‑100 score and detailed facts pinpointing data issues such as impossible values, duplicates, null rates, completeness gaps, type inconsistencies, and statistical outliers. This enables agents to audit and trust data before acting, reducing token usage and preventing costly mistakes in downstream AI workflows.
layout: provider
modified: '2026-11-01'
name: Aidatatools
nav: Providers
network: true
overview: Aidatatools is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Quality, AI Tools, Data Reliability, and API Service.
random_paper: 17
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.19
  coverage:
    artifact_dirs: 10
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
  previous_composite: 2.2
  provenance:
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aidatatools-dev/aidatatools-dev-2026-12-08T092113.png
security:
- kind: domain-security
  name: Aidatatools Domain Security
  slug: aidatatools-dev-domain-security
  summary_line: TLSv1.3
slug: aidatatools-dev
tags:
- Data Quality
- AI Tools
- Data Reliability
- API Service
website: https://aidatatools.dev/
---
