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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tallymesh-com/llms/tallymesh-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tallymesh-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tallymesh-com/hosts/tallymesh-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tallymesh-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tallymesh-com/vendors/tallymesh-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tallymesh-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tallymesh-com/security/tallymesh-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tallymesh-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tallymesh.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://tallymesh.com/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: TallyMesh provides AI-powered cross‑document verification for international trade. Users can upload invoices, bills of lading, packing lists, customs declarations and contracts to receive instant consistency audits, with downloadable PDF or Excel reports. The service applies deterministic rules to ensure data integrity across documents, helping businesses streamline compliance and reduce errors.
layout: provider
modified: '2026-11-26'
name: TallyMesh
nav: Providers
network: true
overview: TallyMesh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Trade, Document Verification, and Compliance.
random_paper: 23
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
    artifact_dirs: 9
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
  provenance:
    conformance: unknown
    mcp: derived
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
security:
- kind: domain-security
  name: TallyMesh Domain Security
  slug: tallymesh-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tallymesh-com
tags:
- Company
- Artificial Intelligence
- Trade
- Document Verification
- Compliance
website: https://tallymesh.com/
---
