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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Galaxy Mind Agentic Access
  operation_count: 10
  slug: galaxymind-space-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Read‑only public API providing Bitcoin market signals, treasury data and a vendor directory. All endpoints are GET‑only and require no authentication.
  name: Galaxy Mind Public API
  slug: galaxy-mind-public-api
- baseURL: https://galaxymind.space
  baseurl_source: declared
  description: Live BTC market signals
  name: Galaxy Mind Market API
  slug: galaxymind-space-market-api
- baseURL: https://galaxymind.space
  baseurl_source: declared
  description: Bitcoin treasury company mNAV
  name: Galaxy Mind Treasuries API
  slug: galaxymind-space-treasuries-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/galaxymind-space/capabilities/galaxymind-space-capability-edges.yml
  title: Galaxy Mind Business Capability Map
  type: CapabilityMap
  url: capabilities/galaxymind-space-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/galaxymind-space/agentic-access/galaxymind-space-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/galaxymind-space-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/galaxymind-space/rules/galaxymind-space-rules.yml
  title: ''
  type: Spectral
  url: rules/galaxymind-space-rules.yml
- group: design
  href: https://artifacts.apis.io/galaxymind-space/vocabulary/galaxymind-space-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/galaxymind-space-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/galaxymind-space/security/galaxymind-space-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/galaxymind-space-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/galaxymind-space/conformance/galaxymind-space-conformance.yml
  title: ''
  type: Conformance
  url: conformance/galaxymind-space-conformance.yml
- group: agent
  href: https://artifacts.apis.io/galaxymind-space/llms/galaxymind-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/galaxymind-space-llms.txt
- group: auth
  href: https://artifacts.apis.io/galaxymind-space/well-known/galaxymind-space-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/galaxymind-space-security.txt
- group: agent
  href: https://artifacts.apis.io/galaxymind-space/well-known/galaxymind-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/galaxymind-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/galaxymind-space/hosts/galaxymind-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/galaxymind-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/galaxymind-space/vendors/galaxymind-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/galaxymind-space-vendors.yml
- group: auth
  href: https://artifacts.apis.io/galaxymind-space/security/galaxymind-space-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/galaxymind-space-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/galaxymind-space/security/galaxymind-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galaxymind-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://galaxymind.space/
- group: docs
  title: ''
  type: Documentation
  url: https://galaxymind.space/docs/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://galaxymind.space/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://galaxymind.space/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://galaxymind.space/status
created: '2026-11-09'
description: Galaxy Mind is a Tennessee bitcoin treasury company that publishes free, independent Bitcoin tools, including a human‑verified directory of merchants that accept Bitcoin on‑chain or Lightning, treasury scoreboards, and hashrate rentals. The platform offers transparent, community‑driven resources for Bitcoin users and merchants.
image: https://galaxymind.space/opengraph-image?b1d903cd62d679b8
layout: provider
modified: '2026-11-09'
name: Galaxy Mind
nav: Providers
network: true
overview: 'Galaxy Mind publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Market API, Treasuries API, and 1 more. Tagged areas include Bitcoin, Treasury, Directory, Marketplace, and Open Source.


  The Galaxy Mind catalog on APIs.io includes 1 Spectral governance ruleset.


  Galaxy Mind''s developer surface includes documentation and 17 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Galaxy Mind API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: galaxymind-space-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 35.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 9.3
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/galaxymind-space/galaxymind-space-2026-12-08T211302.png
security:
- kind: domain-security
  name: Galaxy Mind Domain Security
  slug: galaxymind-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Galaxy Mind Vulnerability Disclosure
  slug: galaxymind-space-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: galaxymind-space
tags:
- Bitcoin
- Treasury
- Directory
- Marketplace
- Open Source
website: https://galaxymind.space/
---
