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
api_count: 1
apis:
- description: API for Ruthven AI platform providing asset provenance and verification.
  name: Ruthven AI API
  slug: ruthven-ai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ruthven-ai/llms/ruthven-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ruthven-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ruthven-ai/hosts/ruthven-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ruthven-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ruthven-ai/vendors/ruthven-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ruthven-ai-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ruthven.ai/developers/
- group: auth
  href: https://artifacts.apis.io/ruthven-ai/security/ruthven-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruthven-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ruthven.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ruthven.ai/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://ruthven.ai/enterprise/
- group: start
  title: ''
  type: GettingStarted
  url: https://ruthven.ai/founder/
- group: auth
  href: https://artifacts.apis.io/ruthven-ai/security/ruthven-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruthven-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ruthven.ai/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI or other machine‑readable contract found on api.ruthven.ai or documentation host.
  evidence:
  - status: 0
    url: https://api.ruthven.ai/openapi.json
  - status: 200
    url: https://ruthven.ai/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Ruthven AI Limited provides an Asset Intelligence Operating System that records, verifies, and presents provenance, integrity, and trust information for digital assets. Founded in 2026 in Edinburgh, the platform enables organizations to audit documents, records, and files, offering machine‑readable evidence of authenticity and compliance, while integrating with existing workflows without taking custody of the data.
image: https://ruthven.ai/og.png
layout: provider
modified: '2026-11-24'
name: Ruthven AI Limited
nav: Providers
network: true
overview: 'Ruthven AI Limited is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Asset Intelligence, Provenance, Edinburgh, and Artificial Intelligence.


  Ruthven AI Limited''s developer surface includes documentation, getting-started guide, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 14.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ruthven AI Limited Domain Security
  slug: ruthven-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ruthven-ai
tags:
- Company
- Asset Intelligence
- Provenance
- Edinburgh
- Artificial Intelligence
website: https://ruthven.ai/
---
