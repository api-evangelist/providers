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
api_count: 1
apis:
- description: API for iLabService platform (no public documentation found)
  name: iLabService API
  slug: ilabservice-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ilabservice/hosts/ilabservice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ilabservice-hosts.yml
- group: other
  href: https://artifacts.apis.io/ilabservice/vendors/ilabservice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ilabservice-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ilabservice.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ilabservice.ai/privacy/
- group: auth
  href: https://artifacts.apis.io/ilabservice/security/ilabservice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ilabservice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ilabservice.ai
coverage:
  checked: '2026-12-17'
  detail: No public OpenAPI or other machine‑readable contract discovered despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.ilabservice.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: iLabService provides real-time LabOps infrastructure for regulated laboratories, enabling turn-key integration of equipment, environmental, inventory, and space signals into audit‑ready operating evidence. Serving pharma, biotech, CRO/CDMO, testing labs, and lab infrastructure teams, the platform offers AIoT hardware, software, and compliance workflows to ensure data integrity, traceability, and regulatory readiness across the lab lifecycle.
image: https://ilabservice.ai/assets/command-center/asset-command-center.jpg
layout: provider
modified: '2026-12-17'
name: iLabService
nav: Providers
network: true
overview: iLabService is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lab Ops, Regulated Labs, AIoT, and Pharma Biotech.
random_paper: 1
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 12.1
      score: 9.7
      weight: 0.15
    base: 8.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: iLabService Domain Security
  slug: ilabservice-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ilabservice
tags:
- Company
- Lab Ops
- Regulated Labs
- AIoT
- Pharma Biotech
website: https://www.ilabservice.ai
---
