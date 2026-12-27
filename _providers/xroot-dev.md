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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/xroot-dev/security/xroot-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/xroot-dev-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/xroot-dev/llms/xroot-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xroot-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/xroot-dev/well-known/xroot-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xroot-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/xroot-dev/well-known/xroot-dev-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xroot-dev-app-security.txt
- group: agent
  href: https://artifacts.apis.io/xroot-dev/well-known/xroot-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xroot-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/xroot-dev/hosts/xroot-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xroot-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/xroot-dev/vendors/xroot-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xroot-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xroot.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xroot.dev/privacy
- group: company
  title: ''
  type: Blog
  url: https://xroot.dev/blog
- group: auth
  href: https://artifacts.apis.io/xroot-dev/security/xroot-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xroot-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xroot-dev/security/xroot-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xroot-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xroot.dev/
coverage:
  checked: '2026-11-29'
  detail: No public API documentation or machine-readable contract was found; the only endpoint discovered (https://api.xroot.dev/mcp) returned 405 Method Not Allowed.
  evidence:
  - status: 405
    url: https://api.xroot.dev/mcp
  reason: not-a-software-company
  state: none
created: '2026-11-28'
description: 'xroot-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://xroot.dev/og-image.png
layout: provider
modified: '2026-11-28'
name: xroot.dev
nav: Providers
network: true
overview: 'xroot.dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solana, Robinhood Chain, On-chain Research, and Wallet Checks.


  xroot.dev''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: xroot.dev Domain Security
  slug: xroot-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: xroot.dev Vulnerability Disclosure
  slug: xroot-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: xroot-dev
tags:
- Solana
- Robinhood Chain
- On-chain Research
- Wallet Checks
website: https://xroot.dev/
---
