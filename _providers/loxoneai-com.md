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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Loxone AI MCP Server as documented
  name: Loxone AI API
  slug: loxone-ai-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/loxoneai-com/security/loxoneai-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/loxoneai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loxoneai-com/well-known/loxoneai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/loxoneai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/loxoneai-com/well-known/loxoneai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loxoneai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/loxoneai-com/hosts/loxoneai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loxoneai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/loxoneai-com/vendors/loxoneai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loxoneai-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://loxoneai.com/status
- group: docs
  title: ''
  type: Documentation
  url: https://loxoneai.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loxoneai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loxoneai.com/terms
- group: auth
  href: https://artifacts.apis.io/loxoneai-com/security/loxoneai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loxoneai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loxoneai-com/security/loxoneai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loxoneai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loxoneai.com/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://loxoneai.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Loxone AI provides a smart home automation platform powered by artificial intelligence, allowing users to control lights, blinds, temperature sensors, and other devices via natural language through popular AI assistants such as Claude, ChatGPT, and Cursor. The service is free, offers encrypted data handling, OAuth‑based authentication, and integrates with Loxone Miniserver both locally and via cloud proxy. It emphasizes privacy, zero subscription fees, and easy setup with just a serial number and credentials.
image: https://loxoneai.com/static/og-image.png
layout: provider
modified: '2026-11-17'
name: Loxone AI
nav: Providers
network: true
overview: 'Loxone AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, Artificial Intelligence, Automation, and IoT.


  Loxone AI''s developer surface includes documentation and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.39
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
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loxoneai-com/loxoneai-com-2026-12-08T225427.png
security:
- kind: domain-security
  name: Loxone AI Domain Security
  slug: loxoneai-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Loxone AI Vulnerability Disclosure
  slug: loxoneai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: loxoneai-com
tags:
- Company
- Smart Home
- Artificial Intelligence
- Automation
- IoT
website: https://loxoneai.com/
---
