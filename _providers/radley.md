---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  title: ''
  type: Security
  url: https://app.radley.health/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/radley/security/radley-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/radley-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.radley.health/
- group: auth
  href: https://artifacts.apis.io/radley/security/radley-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/radley-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/radley/well-known/radley-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/radley-app-security.txt
- group: agent
  href: https://artifacts.apis.io/radley/well-known/radley-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/radley-well-known.yml
- group: other
  href: https://artifacts.apis.io/radley/hosts/radley-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/radley-hosts.yml
- group: other
  href: https://artifacts.apis.io/radley/vendors/radley-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/radley-vendors.yml
- group: auth
  href: https://artifacts.apis.io/radley/security/radley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radley-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://radley.health/
- group: start
  title: ''
  type: Login
  url: https://app.radley.health/
coverage:
  checked: '2026-12-23'
  detail: Radley is a radiology reading practice whose single-page site (radley.health, which answers every path with its homepage) offers only a partner contact form and a clinician sign-in at app.radley.health; it publishes no API docs, contract, SDK or MCP server.
  evidence:
  - status: 200
    url: https://radley.health/
  - status: 200
    url: https://app.radley.health/
  - status: 200
    url: https://trust.radley.health/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Radley (Radley AI, Inc.) is an AI-native radiology practice: hospitals and imaging centers send it imaging studies, AI drafts each report, and a board-certified radiologist reviews, corrects and signs it, with results routed to ordering providers, critical findings called and follow-ups tracked. Radley connects to customer PACS and RIS itself; it does not publish a public API or developer program. Founded by former Carbon Health operators and backed by Y Combinator.'
image: https://radley.health/assets/og.png
layout: provider
modified: '2026-12-23'
name: Radley
nav: Providers
network: true
overview: Radley is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Radiology, Medical Imaging, and Artificial Intelligence.
plans:
- name: Radley Plans Pricing
  plan_count: 0
  slug: radley-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Radley Rate Limits
  slug: radley-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 12.1
      score: 15.4
      weight: 0.15
    base: 11.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Radley Domain Security
  slug: radley-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Radley Vulnerability Disclosure
  slug: radley-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Radley Trust Center
  slug: radley-trust-center
  summary_line: HIPAA
slug: radley
tags:
- Company
- Healthcare
- Radiology
- Medical Imaging
- Artificial Intelligence
- Teleradiology
website: https://radley.health/
---
