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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer documentation and API reference for zdte.ai
  name: zdte.ai Developer Portal
  slug: zdteai-developer-portal
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/zdte-ai/security/zdte-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zdte-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/zdte-ai/conformance/zdte-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zdte-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zdte-ai/llms/zdte-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zdte-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/zdte-ai/well-known/zdte-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zdte-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/zdte-ai/well-known/zdte-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zdte-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/zdte-ai/well-known/zdte-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zdte-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zdte-ai/hosts/zdte-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zdte-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/zdte-ai/vendors/zdte-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zdte-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zdte.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zdte.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://zdte.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.zdte.ai
- group: auth
  href: https://artifacts.apis.io/zdte-ai/security/zdte-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zdte-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zdte-ai/security/zdte-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zdte-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zdte.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://zdte.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://zdte.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://zdte.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.zdte.ai
coverage:
  checked: '2026-11-29'
  detail: Developer portal at https://zdte.ai/developers returns HTML rendered via JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://zdte.ai/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: zdte.ai is a market-structure analytics software platform for SPX and 0‑day‑to‑expiration (0DTE) options traders. It provides proprietary insights into dealer gamma exposure, call and put walls, the gamma flip, and overall options flow. The service offers a free plan with guides and aims to help traders understand market dynamics and positioning.
image: https://zdte.ai/og-image.jpg?v=3
layout: provider
modified: '2026-11-29'
name: zdte.ai
nav: Providers
network: true
overview: 'zdte.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Analytics, Options, Market Structure, and SPX.


  zdte.ai''s developer surface includes documentation, pricing, engineering blog, API reference, and 15 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: zdte.ai Domain Security
  slug: zdte-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: zdte.ai Vulnerability Disclosure
  slug: zdte-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zdte-ai
tags:
- Finance
- Analytics
- Options
- Market Structure
- SPX
website: https://zdte.ai/
---
