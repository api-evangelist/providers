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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.mastercontrol.com/trust/
- group: other
  href: https://artifacts.apis.io/mastercontrolinc/hosts/mastercontrolinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mastercontrolinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/mastercontrolinc/vendors/mastercontrolinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mastercontrolinc-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mastercontrol.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mastercontrol.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mastercontrol.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mastercontrol.com/news/mastercontrol-iso-42001-certification/
- group: docs
  title: ''
  type: Documentation
  url: https://help.mastercontrol.com/
- group: auth
  href: https://artifacts.apis.io/mastercontrolinc/security/mastercontrolinc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mastercontrolinc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mastercontrolinc/security/mastercontrolinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mastercontrolinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mastercontrol.com
coverage:
  checked: '2026-12-15'
  detail: No public API documentation or machine-readable contract was found despite probing common spec URLs.
  evidence:
  - status: no-response
    url: https://api.mastercontrol.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: MasterControl provides cloud‑based quality‑management, compliance, and manufacturing software for life‑science and regulated industries. Its platform helps companies automate document control, change management, training, audit, risk, and product lifecycle processes, delivering faster validation, better data insight, and regulatory compliance across pharma, medical‑device, and biotech sectors.
layout: provider
modified: '2026-12-15'
name: MasterControl
nav: Providers
network: true
overview: 'MasterControl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quality Management, Manufacturing Execution, Asset Management, Life Sciences, and Regulated Industries.


  MasterControl''s developer surface includes pricing, documentation, and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 14.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MasterControl Domain Security
  slug: mastercontrolinc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: MasterControl Trust Center
  slug: mastercontrolinc-trust-center
  summary_line: ISO 27001, ISO 27017, FedRAMP
slug: mastercontrolinc
tags:
- Quality Management
- Manufacturing Execution
- Asset Management
- Life Sciences
- Regulated Industries
- AI Platform
website: https://www.mastercontrol.com
---
