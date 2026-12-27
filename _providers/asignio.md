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
    consent_identity: signal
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/asignio/llms/asignio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asignio-llms.txt
- group: other
  href: https://artifacts.apis.io/asignio/hosts/asignio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asignio-hosts.yml
- group: other
  href: https://artifacts.apis.io/asignio/vendors/asignio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asignio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/asignio/security/asignio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asignio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.web.asignio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.web.asignio.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.web.asignio.com/pricing
- group: company
  title: ''
  type: About
  url: https://www.web.asignio.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.web.asignio.com/contact
coverage:
  checked: 2026-09-26
  detail: No machine‑readable OpenAPI or other contract discovered; API endpoints return 404 and documentation appears to be rendered via Wix without downloadable specs.
  evidence:
  - status: 404
    url: https://api.asignio.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Asignio provides biometric authentication solutions that replace passwords with user‑drawn signatures, facial and voice biometrics. Their platform combats phishing, ransomware and deep‑fake attacks by verifying identity through AI‑driven behavioral markers, live selfie checks and multi‑modal biometrics, offering a password‑less, fraud‑resistant sign‑in experience for web and mobile applications.
layout: provider
modified: '2026-09-26'
name: Asignio
nav: Providers
network: true
overview: 'Asignio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biometric, Authentication, Security, Identity, and Fraud Prevention.


  Asignio''s developer surface includes engineering blog, pricing, and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 17.9
      score: 3.2
      weight: 0.15
    base: 7.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asignio/asignio-2026-10-11T100537.png
security:
- kind: domain-security
  name: Asignio Domain Security
  slug: asignio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asignio
tags:
- Biometric
- Authentication
- Security
- Identity
- Fraud Prevention
website: https://www.web.asignio.com/
---
