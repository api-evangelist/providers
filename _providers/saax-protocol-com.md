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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SAAX Protocol Agentic Access
  operation_count: 3
  slug: saax-protocol-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://saax-protocol.com
  baseurl_source: declared
  description: The Health API from SAAX Protocol — 1 operation(s) for health.
  name: SAAX Protocol Health API
  slug: saax-protocol-com-health-api
- baseURL: https://saax-protocol.com
  baseurl_source: declared
  description: The Receipt API from SAAX Protocol — 1 operation(s) for receipt.
  name: SAAX Protocol Receipt API
  slug: saax-protocol-com-receipt-api
- baseURL: https://saax-protocol.com
  baseurl_source: declared
  description: The Route API from SAAX Protocol — 1 operation(s) for route.
  name: SAAX Protocol Route API
  slug: saax-protocol-com-route-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/saax-protocol-com/agentic-access/saax-protocol-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saax-protocol-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/saax-protocol-com/rules/saax-protocol-com-rules.yml
  title: ''
  type: Spectral
  url: rules/saax-protocol-com-rules.yml
- group: design
  href: https://artifacts.apis.io/saax-protocol-com/conventions/saax-protocol-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/saax-protocol-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/saax-protocol-com/conventions/saax-protocol-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/saax-protocol-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/saax-protocol-com/errors/saax-protocol-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saax-protocol-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saax-protocol-com/conformance/saax-protocol-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saax-protocol-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saax-protocol-com/llms/saax-protocol-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saax-protocol-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/saax-protocol-com/well-known/saax-protocol-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saax-protocol-com-security.txt
- group: agent
  href: https://artifacts.apis.io/saax-protocol-com/well-known/saax-protocol-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saax-protocol-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/saax-protocol-com/hosts/saax-protocol-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saax-protocol-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saax-protocol-com/vendors/saax-protocol-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saax-protocol-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://saax-protocol.com/status
- group: auth
  title: ''
  type: Security
  url: https://saax-protocol.com/security
- group: docs
  title: ''
  type: Documentation
  url: https://saax-protocol.com/docs
- group: company
  title: ''
  type: Blog
  url: https://saax-protocol.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://saax-protocol.com/docs#discovery-quickstart
- group: auth
  href: https://artifacts.apis.io/saax-protocol-com/security/saax-protocol-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/saax-protocol-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/saax-protocol-com/security/saax-protocol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saax-protocol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saax-protocol.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saax-protocol.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saax-protocol.com/privacy
created: '2026-11-23'
description: SAAX Protocol is a vendor-neutral standard that enables durable, agentic commerce commitments. It provides signed discovery, buyer‑authorized commitments, live base immediate payments, and verified custody tests on Sepolia. The protocol defines authorization, agreed terms, fulfillment evidence, recovery rules, and settlement references, with component‑specific maturity labels to ensure auditable economic interactions between autonomous systems.
image: https://saax-protocol.com/assets/og-image.png
layout: provider
modified: '2026-11-23'
name: SAAX Protocol
nav: Providers
network: true
overview: 'SAAX Protocol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Receipt API, and Route API. Tagged areas include Blockchain, Protocol, Finance, Decentralized, and Smart Contracts.


  The SAAX Protocol catalog on APIs.io includes 1 Spectral governance ruleset.


  SAAX Protocol''s developer surface includes documentation, engineering blog, getting-started guide, and 18 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: SAAX Protocol API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: saax-protocol-com-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.02
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 49.8
    developer_ergonomics: 23.3
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SAAX Protocol Domain Security
  slug: saax-protocol-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAAX Protocol Vulnerability Disclosure
  slug: saax-protocol-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: saax-protocol-com
tags:
- Blockchain
- Protocol
- Finance
- Decentralized
- Smart Contracts
website: https://saax-protocol.com/
---
