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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Public API documentation is not publicly available; the website provides product information but no machine‑readable OpenAPI or other contract.
  name: Lexroom API
  slug: lexroom-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/lexroom/hosts/lexroom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexroom-hosts.yml
- group: other
  href: https://artifacts.apis.io/lexroom/vendors/lexroom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lexroom-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lexroom/security/lexroom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexroom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lexroom.ai
coverage:
  checked: '2026-12-05'
  detail: The website provides product information but no public machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.lexroom.ai/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lexroom is a European legal technology company that provides AI‑powered tools for legal professionals, including legal research, document analysis, and drafting. The platform combines verified sources and large‑language‑model assistance to help law firms, businesses, public administrations, and individual lawyers work more efficiently. Lexroom emphasizes data privacy, GDPR compliance, and ISO‑27001 security standards.
layout: provider
modified: '2026-12-05'
name: Lexroom
nav: Providers
network: true
overview: Lexroom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Software-as-a-Service, Europe, and Document Automation.
random_paper: 18
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexroom/lexroom-2026-12-08T224528.png
security:
- kind: domain-security
  name: Lexroom Domain Security
  slug: lexroom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lexroom
tags:
- Legal Tech
- Artificial Intelligence
- Software-as-a-Service
- Europe
- Document Automation
website: https://www.lexroom.ai
---
