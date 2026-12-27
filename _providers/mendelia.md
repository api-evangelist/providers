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
- group: other
  href: https://artifacts.apis.io/mendelia/hosts/mendelia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mendelia-hosts.yml
- group: other
  href: https://artifacts.apis.io/mendelia/vendors/mendelia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mendelia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mendelia/security/mendelia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mendelia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mendelia.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mendelia.com/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Mendelia provides AI‑driven automation for prior authorization and eligibility verification, streamlining patient access for healthcare providers. Its platform reduces paperwork, speeds approvals, and lowers denial rates, helping clinics focus on care rather than administrative tasks. Backed by Y Combinator, Mendelia integrates with EHR systems and offers real‑time analytics and AI call‑center support for payer interactions.
image: https://mendelia.com/og-image.png
layout: provider
modified: '2026-12-21'
name: Mendelia
nav: Providers
network: true
overview: Mendelia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Automation, Prior Authorization, and Eligibility.
random_paper: 31
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mendelia Domain Security
  slug: mendelia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mendelia
tags:
- Healthcare
- Artificial Intelligence
- Automation
- Prior Authorization
- Eligibility
- Company
website: https://mendelia.com/
---
