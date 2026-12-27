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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/portmem-com/well-known/portmem-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portmem-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/portmem-com/hosts/portmem-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/portmem-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/portmem-com/vendors/portmem-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/portmem-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://portmem.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portmem.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/portmem-com/security/portmem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portmem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://portmem.com/
coverage:
  checked: '2026-11-21'
  detail: OpenAPI spec not found at https://api.portmem.com/openapi.json (404)
  evidence:
  - status: 404
    url: https://api.portmem.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PortMem provides an AI‑assisted document review platform that ingests, retrieves, and verifies AI‑generated reports against source documents. The service operates in public beta, offering a console and API for uploading documents, running retrieval, and obtaining sign‑off‑ready verdicts. It emphasizes data privacy, with processing on Google Cloud and optional air‑gap deployment, and does not use uploaded content to train models. PortMem aims to accelerate review workflows while maintaining auditability and cryptographic proof of decisions.
image: https://portmem.com/assets/og-certificate.png
layout: provider
modified: '2026-11-21'
name: PortMem
nav: Providers
network: true
overview: PortMem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Document Review, Audit, Privacy, and Beta.
random_paper: 16
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PortMem Domain Security
  slug: portmem-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: portmem-com
tags:
- Artificial Intelligence
- Document Review
- Audit
- Privacy
- Beta
website: https://portmem.com/
---
