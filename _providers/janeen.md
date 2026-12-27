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
- description: Janeen provides an automated prior authorization platform; no public developer documentation or machine-readable API contract is available.
  name: Janeen API
  slug: janeen-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.janeen.care/security
- group: other
  href: https://artifacts.apis.io/janeen/hosts/janeen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/janeen-hosts.yml
- group: other
  href: https://artifacts.apis.io/janeen/vendors/janeen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/janeen-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.janeen.care/terms
- group: auth
  title: ''
  type: Security
  url: https://www.janeen.care/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.janeen.care/privacy
- group: auth
  href: https://artifacts.apis.io/janeen/security/janeen-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/janeen-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/janeen/security/janeen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/janeen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://janeen.care
coverage:
  checked: '2026-12-17'
  detail: The website presents the product but offers no public API documentation or machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.janeen.care/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Janeen provides an automated prior authorization platform for infusion clinics, handling benefit investigations, insurer communications, and approval workflows. The service streamlines the complex prior authorization process, reducing administrative burden and accelerating patient treatment timelines. Built for healthcare providers, it offers a SaaS solution with an API that integrates into clinic systems, enabling real-time status tracking and secure data handling. Backed by Y Combinator, Janeen aims to improve care efficiency and patient outcomes through technology.
layout: provider
modified: '2026-12-17'
name: Janeen
nav: Providers
network: true
overview: Janeen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Software-as-a-Service, Prior Authorization, and Infusion Clinics.
random_paper: 25
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 12.1
      score: 17.5
      weight: 0.15
    base: 12.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 9.5
  previous_composite: 13.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Janeen Domain Security
  slug: janeen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Janeen Trust Center
  slug: janeen-trust-center
  summary_line: SOC 2
slug: janeen
tags:
- Company
- Healthcare
- Software-as-a-Service
- Prior Authorization
- Infusion Clinics
website: https://janeen.care
---
