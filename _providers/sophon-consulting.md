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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference (no public documentation)
  name: Sophon Consulting API
  slug: sophon-consulting-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sophon-consulting/llms/sophon-consulting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sophon-consulting-llms.txt
- group: agent
  href: https://artifacts.apis.io/sophon-consulting/well-known/sophon-consulting-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sophon-consulting-well-known.yml
- group: other
  href: https://artifacts.apis.io/sophon-consulting/hosts/sophon-consulting-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sophon-consulting-hosts.yml
- group: other
  href: https://artifacts.apis.io/sophon-consulting/vendors/sophon-consulting-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sophon-consulting-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sophon-consulting/security/sophon-consulting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sophon-consulting-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sophon.consulting/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sophon.consulting/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sophon.consulting/terms
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only a 404 API reference page exists.
  evidence:
  - status: 404
    url: https://www.sophon.consulting/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sophon Consulting provides applied AI consulting and engineering services, helping enterprises automate and optimize complex workflows through bespoke intelligence solutions. Their offerings include AI‑driven financial reconciliation, contract analysis, support ticket triage, and knowledge‑base assistance, delivered via custom models, control loops, and data pipelines. The firm emphasizes adaptive optimization, multi‑agent orchestration, and integration with existing ERP, databases, and APIs to turn unstructured data into actionable insights.
image: https://www.sophon.consulting/opengraph-image?5bfce98a0cde849b
layout: provider
modified: '2026-11-25'
name: Sophon Consulting
nav: Providers
network: true
overview: Sophon Consulting is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Consulting, Applied-Intelligence, Automation, and Engineering.
random_paper: 2
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sophon Consulting Domain Security
  slug: sophon-consulting-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sophon-consulting
tags:
- Artificial Intelligence
- Consulting
- Applied-Intelligence
- Automation
- Engineering
website: https://www.sophon.consulting/
---
