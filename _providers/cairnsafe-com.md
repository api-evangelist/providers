---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable API for safety standards and citation data
  name: MCP
  slug: mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/cairnsafe-com/plans/cairnsafe-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cairnsafe-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cairnsafe.com/security
- group: design
  href: https://artifacts.apis.io/cairnsafe-com/conformance/cairnsafe-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cairnsafe-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cairnsafe-com/llms/cairnsafe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cairnsafe-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cairnsafe-com/mcp/cairnsafe-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cairnsafe-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cairnsafe-com/well-known/cairnsafe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cairnsafe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cairnsafe-com/hosts/cairnsafe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cairnsafe-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cairnsafe-com/vendors/cairnsafe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cairnsafe-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cairnsafe.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://cairnsafe.com/support
- group: auth
  title: ''
  type: Security
  url: https://cairnsafe.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cairnsafe.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://cairnsafe.com/pricing
- group: start
  title: ''
  type: Login
  url: https://cairnsafe.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://cairnsafe.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cairnsafe.com/developers/mcp
- group: auth
  href: https://artifacts.apis.io/cairnsafe-com/security/cairnsafe-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cairnsafe-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cairnsafe-com/security/cairnsafe-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cairnsafe-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cairnsafe-com/security/cairnsafe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cairnsafe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cairnsafe.com/
- group: commercial
  href: https://artifacts.apis.io/cairnsafe-com/terms/cairnsafe-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cairnsafe-com-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/cairnsafe-com/ai-preferences/cairnsafe-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cairnsafe-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cairnsafe-com/data-license/cairnsafe-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cairnsafe-com-data-license.yml
created: '2026-11-03'
description: Cairn provides citation‑grounded answers from the complete federal OSHA compliance record. Built for safety and operations teams, the platform offers searchable, referenced information to help organizations make compliance decisions with confidence. It aggregates the public OSHA record and presents it in an easy‑to‑use interface, ensuring every answer cites its source.
image: https://cairnsafe.com/og-default.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at cairnsafe.com.
  name: Cairn MCP Server
  slug: cairnsafe-com-mcp-yml
modified: '2026-11-03'
name: Cairn
nav: Providers
network: true
overview: 'Cairn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, OSHA, Compliance, Safety, and Research.


  Cairn''s developer surface includes support, pricing, documentation, and 20 more developer resources.'
plans:
- name: Cairn Plans Pricing
  plan_count: 3
  slug: cairnsafe-com-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 32.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cairnsafe-com/cairnsafe-com-2026-12-08T195147.png
security:
- kind: domain-security
  name: Cairn Domain Security
  slug: cairnsafe-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cairn Vulnerability Disclosure
  slug: cairnsafe-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Cairn Trust Center
  slug: cairnsafe-com-trust-center
  summary_line: HIPAA
slug: cairnsafe-com
tags:
- Company
- OSHA
- Compliance
- Safety
- Research
- Platform
website: https://cairnsafe.com/
---
