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
- description: SHIELD delivers real-time device‑based fraud intelligence, enabling detection of malicious devices and prevention of account takeover, transaction fraud, and other abuse.
  name: SHIELD API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/shield-com/llms/shield-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shield-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shield-com/hosts/shield-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shield-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shield-com/vendors/shield-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shield-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shield.com/terms
- group: operate
  title: ''
  type: Support
  url: https://shield.com/contact-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shield.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://shield.com/press
- group: company
  title: ''
  type: Blog
  url: https://shield.com/blog
- group: auth
  href: https://artifacts.apis.io/shield-com/security/shield-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shield-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shield.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shield.com/
coverage:
  checked: '2026-11-13'
  detail: Provider's documentation is publicly accessible but contains no machine‑readable API contract such as OpenAPI or GraphQL.
  evidence:
  - status: 200
    url: https://docs.shield.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: SHIELD provides a device‑first fraud intelligence platform that protects digital businesses from account takeovers, bot attacks, fake accounts and other abuse. Trusted by leading super‑apps, e‑wallets, ride‑hailing and e‑commerce platforms, SHIELD delivers real‑time device intelligence, global threat coverage and AI‑driven detection to stop fraud and ensure fair access for users.
image: https://cdn.prod.website-files.com/5f9ff3f1191b5c3173fb4c22/63ca72f405897c4b347c3a26_shield-thumb-01.jpg
layout: provider
modified: '2026-11-12'
name: SHIELD
nav: Providers
network: true
overview: 'SHIELD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fraud Prevention, Device-First, Artificial Intelligence, and Detection.


  SHIELD''s developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.36
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SHIELD Domain Security
  slug: shield-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: shield-com
tags:
- Company
- Fraud Prevention
- Device-First
- Artificial Intelligence
- Detection
website: https://shield.com
---
