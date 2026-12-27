---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TRM Labs Agentic Access
  operation_count: 5
  slug: trm-labs-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.chainabuse.com/v0
  baseurl_source: contract
  description: Contribute, retrieve, and look up scam reports.
  name: TRM Labs Reports API
  phrasing_intents:
  - id: GetReports
    intent: Check whether an address or domain is reported
    question: Has this wallet been reported as a scam?
  - id: CreateReports
    intent: Report a scam address or domain
    question: How do I report a wallet that scammed people?
  - id: Report
    intent: Get one scam report
    question: What does a specific scam report say?
  phrasing_ops: 3
  slug: trm-labs-reports-api
- baseURL: https://api.chainabuse.com/v0
  baseurl_source: contract
  description: Check whether an address is sanctioned.
  name: TRM Labs Sanctions API
  phrasing_intents:
  - id: CheckSanctionedAddress
    intent: Check whether an address is on sanctions lists
    question: Is this address on any sanctions lists?
  phrasing_ops: 1
  slug: trm-labs-sanctions-api
- baseURL: https://api.trmlabs.com
  baseurl_source: declared
  description: The Sanctions Screening API from TRM Labs — 1 operation(s) for sanctions screening.
  name: TRM Labs Sanctions Screening API
  phrasing_intents:
  - id: PublicV1SanctionsScreeningPost
    intent: Screen blockchain addresses for sanctions exposure
    question: Is this wallet address on any sanctions list?
  phrasing_ops: 1
  slug: trm-labs-sanctions-screening-api
artifact_total: 15
collections:
- collection_type: open
  name: Chainabuse Public Reports API
  slug: open-trm-labs-reports-api
- collection_type: open
  name: Chainabuse Public Reports Sanctions API
  slug: open-trm-labs-sanctions-api
- collection_type: open
  name: Chainabuse Public Reports Sanctions Screening API
  slug: open-trm-labs-sanctions-screening-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.trmlabs.com/resources/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.trmlabs.com/resources/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/trm-labs/capabilities/trm-labs-capability-edges.yml
  title: TRM Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/trm-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/trm-labs/overlays/trm-labs-chainabuse-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trm-labs-chainabuse-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trm-labs/agentic-access/trm-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trm-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trm-labs/security/trm-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trm-labs-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trmlabs.com/
- group: auth
  href: https://artifacts.apis.io/trm-labs/security/trm-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trm-labs-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.trmlabs.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/trm-labs/security/trm-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trm-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trm-labs/authentication/trm-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trm-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/trm-labs/errors/trm-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trm-labs-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/trm-labs/rate-limits/trm-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trm-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/trm-labs/conventions/trm-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trm-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/trm-labs/lifecycle/trm-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trm-labs-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trmlabs.com
- group: design
  href: https://artifacts.apis.io/trm-labs/conformance/trm-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trm-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/trm-labs/data-model/trm-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trm-labs-data-model.yml
- group: agent
  href: https://artifacts.apis.io/trm-labs/mcp/trm-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/trm-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trm-labs/llms/trm-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trm-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/trm-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trmlabs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trmlabs.com/guides/chainabuse/welcome-to-chainabuse-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trmlabs.com/guides/chainabuse/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.trmlabs.com/guides/chainabuse/contact
- group: company
  title: ''
  type: Blog
  url: https://www.trmlabs.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trmlabs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trmlabs.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.trmlabs.com/products/sanctions
- group: company
  title: ''
  type: Website
  url: https://www.trmlabs.com/
- group: other
  href: https://artifacts.apis.io/trm-labs/privacy/trm-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trm-labs-privacy-policy.yml
created: '2026-07-17'
description: TRM Labs is a blockchain intelligence company that helps financial institutions, crypto businesses, and government agencies detect and investigate crypto-related fraud, money laundering, and sanctions violations. Its public API surface includes the TRM Sanctions API for screening blockchain addresses against sanctions lists, and the Chainabuse Public API (community-sourced scam reporting) for contributing, retrieving, and looking up reports of malicious addresses, tokens, transactions, and domains. Both APIs use HTTP Basic authentication and are documented at docs.trmlabs.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trm-labs.png
layout: provider
modified: '2026-10-06'
name: TRM Labs
nav: Providers
network: true
overview: 'TRM Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Reports API, Sanctions API, and Sanctions Screening API. Tagged areas include Company, Cryptocurrency, Blockchain, Compliance, and Sanctions.


  The TRM Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  TRM Labs'' developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, signup flow, and 24 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 3
  name: TRM Labs Rate Limits
  slug: trm-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: TRM Labs API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: trm-labs-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.47
  coverage:
    artifact_dirs: 28
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 58.0
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trm-labs/trm-labs-2026-08-17T082443.png
security:
- kind: authentication
  name: TRM Labs Authentication
  slug: trm-labs-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: TRM Labs Domain Security
  slug: trm-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TRM Labs Vulnerability Disclosure
  slug: trm-labs-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: TRM Labs Trust Center
  slug: trm-labs-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP
skill_count: 2
skills:
- name: Look up and contribute Chainabuse scam reports
  slug: trm-labs-scam-reports
  url: https://artifacts.apis.io/trm-labs/skills/trm-labs-scam-reports.md
- name: Screen a blockchain address for sanctions exposure
  slug: trm-labs-screen-sanctions
  url: https://artifacts.apis.io/trm-labs/skills/trm-labs-screen-sanctions.md
slug: trm-labs
tags:
- Company
- Cryptocurrency
- Blockchain
- Compliance
- Sanctions
- Fraud Prevention
- AML
- Blockchain Intelligence
website: https://www.trmlabs.com/
---
