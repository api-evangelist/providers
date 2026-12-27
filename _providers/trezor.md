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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trezor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://trezor.io/support/a/how-to-report-a-security-issue
- group: agent
  href: https://artifacts.apis.io/trezor/llms/trezor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trezor-llms.txt
- group: auth
  href: https://artifacts.apis.io/trezor/well-known/trezor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trezor-security.txt
- group: agent
  href: https://artifacts.apis.io/trezor/well-known/trezor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trezor-well-known.yml
- group: other
  href: https://artifacts.apis.io/trezor/hosts/trezor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trezor-hosts.yml
- group: other
  href: https://artifacts.apis.io/trezor/vendors/trezor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trezor-vendors.yml
- group: build
  href: https://artifacts.apis.io/trezor/packages/trezor-packages.yml
  title: ''
  type: SDKs
  url: packages/trezor-packages.yml
- group: build
  href: https://artifacts.apis.io/trezor/packages/trezor-packages.yml
  title: ''
  type: Packages
  url: packages/trezor-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trezor
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trezor.io/
- group: auth
  href: https://artifacts.apis.io/trezor/security/trezor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trezor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trezor/security/trezor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trezor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trezor.io/
- group: company
  title: ''
  type: Blog
  url: https://trezor.io/blog
- group: operate
  title: ''
  type: Support
  url: https://trezor.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trezor.io/terms-of-use
- group: start
  title: ''
  type: SecurityPortal
  url: https://trezor.io/security
coverage:
  checked: '2026-11-16'
  detail: The developer docs return rendered HTML/403 pages, preventing machine‑readable OpenAPI discovery.
  evidence:
  - status: 403
    url: https://trezor.io/api-docs/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Trezor is a hardware wallet company that provides secure, offline storage for cryptocurrencies. Founded by SatoshiLabs, it offers the Trezor One and Model T devices, along with the Trezor Suite app for managing assets across multiple blockchains. The company emphasizes open‑source firmware, robust security features, and user‑friendly recovery options, serving millions of crypto users worldwide.
image: https://imagedelivery.net/dvYzklbs_b5YaLRtI16Mnw/ac26f19b-9ea9-4871-2405-a5ca51fffb00/public
layout: provider
modified: '2026-11-16'
name: Trezor
nav: Providers
network: true
overview: 'Trezor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware Wallet, Cryptocurrency, Security, and Open Source.


  Trezor''s developer surface includes documentation, engineering blog, support, and 15 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 19.5
      score: 18.6
      weight: 0.15
    base: 16.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.93
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    conformance: unknown
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trezor Domain Security
  slug: trezor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Trezor Vulnerability Disclosure
  slug: trezor-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trezor
tags:
- Company
- Hardware Wallet
- Cryptocurrency
- Security
- Open Source
website: https://trezor.io/
---
