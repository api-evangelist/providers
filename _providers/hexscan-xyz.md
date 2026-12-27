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
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: HexScan Agentic Access
  operation_count: 7
  slug: hexscan-xyz-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://hexscan.xyz
  baseurl_source: declared
  description: The Health API from HexScan — 1 operation(s) for health.
  name: HexScan Health API
  slug: hexscan-xyz-health-api
- baseURL: https://hexscan.xyz
  baseurl_source: declared
  description: The Honeypot API from HexScan — 1 operation(s) for honeypot.
  name: HexScan Honeypot API
  slug: hexscan-xyz-honeypot-api
- baseURL: https://hexscan.xyz
  baseurl_source: declared
  description: The Llms.txt API from HexScan — 1 operation(s) for llms.txt.
  name: HexScan Llms.txt API
  slug: hexscan-xyz-llms-txt-api
- baseURL: https://hexscan.xyz
  baseurl_source: declared
  description: The Scan API from HexScan — 1 operation(s) for scan.
  name: HexScan Scan API
  slug: hexscan-xyz-scan-api
- baseURL: https://hexscan.xyz
  baseurl_source: declared
  description: The Simulate API from HexScan — 1 operation(s) for simulate.
  name: HexScan Simulate API
  slug: hexscan-xyz-simulate-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/hexscan-xyz/capabilities/hexscan-xyz-capability-edges.yml
  title: HexScan Business Capability Map
  type: CapabilityMap
  url: capabilities/hexscan-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hexscan-xyz/agentic-access/hexscan-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hexscan-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hexscan-xyz/rules/hexscan-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/hexscan-xyz-rules.yml
- group: operate
  href: https://artifacts.apis.io/hexscan-xyz/changelog/hexscan-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hexscan-xyz-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hexscan-xyz/security/hexscan-xyz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hexscan-xyz-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/hexscan-xyz/errors/hexscan-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hexscan-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hexscan-xyz/conformance/hexscan-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hexscan-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hexscan-xyz/llms/hexscan-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hexscan-xyz-llms.txt
- group: auth
  href: https://artifacts.apis.io/hexscan-xyz/well-known/hexscan-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hexscan-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/hexscan-xyz/well-known/hexscan-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hexscan-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/hexscan-xyz/hosts/hexscan-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hexscan-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/hexscan-xyz/vendors/hexscan-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hexscan-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hexscan-xyz/security/hexscan-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hexscan-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hexscan-xyz/security/hexscan-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hexscan-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hexscan.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://hexscan.xyz/llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://hexscan.xyz/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://hexscan.xyz/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hexscan.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hexscan.xyz/privacy
created: '2026-11-11'
description: HexScan provides a token security scanner that evaluates ERC‑20 tokens for honeypot, rug‑pull, and scam risks. It returns a risk score from 0‑100 based on on‑chain checks and GoPlus data. The service is pay‑per‑scan via x402 and is not an audit. HexScan aims to help investors quickly assess token safety before purchase.
image: https://hexscan.xyz/og.jpg
layout: provider
modified: '2026-11-11'
name: HexScan
nav: Providers
network: true
overview: 'HexScan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, Honeypot API, Llms.txt API, and 2 more. Tagged areas include Company, Token Security, Cryptocurrency, Blockchain, and Risk Assessment.


  The HexScan catalog on APIs.io includes 1 Spectral governance ruleset.


  HexScan''s developer surface includes changelog, documentation, and 18 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: HexScan API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: hexscan-xyz-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 9.3
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hexscan-xyz/hexscan-xyz-2026-12-08T214504.png
security:
- kind: domain-security
  name: HexScan Domain Security
  slug: hexscan-xyz-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: HexScan Vulnerability Disclosure
  slug: hexscan-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hexscan-xyz
tags:
- Company
- Token Security
- Cryptocurrency
- Blockchain
- Risk Assessment
website: https://hexscan.xyz/
---
