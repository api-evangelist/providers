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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/faultkey-com/llms/faultkey-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faultkey-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/faultkey-com/well-known/faultkey-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/faultkey-com-security.txt
- group: agent
  href: https://artifacts.apis.io/faultkey-com/well-known/faultkey-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faultkey-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/faultkey-com/hosts/faultkey-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faultkey-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/faultkey-com/vendors/faultkey-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faultkey-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://faultkey.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/faultkey-com/security/faultkey-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faultkey-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faultkey-com/security/faultkey-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faultkey-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faultkey.com/
- group: docs
  title: ''
  type: Documentation
  url: https://faultkey.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://faultkey.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://faultkey.com/getting-started
coverage:
  checked: '2026-11-07'
  detail: Documentation pages are JavaScript‑rendered and contain no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://faultkey.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: FaultKey provides deterministic, signed, Bitcoin‑anchored CausalCertificateV1 receipts that attribute AI‑incident liability among vendor, deployer, and user. The platform offers a free MCP demo and paid tiers with ed25519 signatures and portfolio analysis, targeting AI insurers, regulated firms, and enterprises seeking transparent AI liability attribution.
image: https://faultkey.com/og/og-default.png
layout: provider
modified: '2026-11-07'
name: FaultKey
nav: Providers
network: true
overview: 'FaultKey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Liability, Governance, Bitcoin, and MCP.


  FaultKey''s developer surface includes documentation, pricing, getting-started guide, and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 15.1
      score: 14.5
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FaultKey Domain Security
  slug: faultkey-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FaultKey Vulnerability Disclosure
  slug: faultkey-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: faultkey-com
tags:
- Artificial Intelligence
- Liability
- Governance
- Bitcoin
- MCP
website: https://faultkey.com/
---
