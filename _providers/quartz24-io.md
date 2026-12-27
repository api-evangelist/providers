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
    agent_card: flavored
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Quartz/24 Proof Agentic Access
  operation_count: 2
  slug: quartz24-io-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://quartz24.io
  baseurl_source: declared
  description: The Public API from Quartz/24 Proof, for public.
  name: Quartz/24 Proof Public API
  slug: quartz24-io-public-api
artifact_total: 4
common:
- group: docs
  title: ''
  type: APIReference
  url: https://quartz24.io/llms.txt
- group: agent
  href: https://artifacts.apis.io/quartz24-io/agentic-access/quartz24-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quartz24-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/quartz24-io/rules/quartz24-io-rules.yml
  title: ''
  type: Spectral
  url: rules/quartz24-io-rules.yml
- group: design
  href: https://artifacts.apis.io/quartz24-io/errors/quartz24-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quartz24-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quartz24-io/conformance/quartz24-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quartz24-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quartz24-io/llms/quartz24-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quartz24-io-llms.txt
- group: other
  href: https://artifacts.apis.io/quartz24-io/a2a/quartz24-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/quartz24-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/quartz24-io/well-known/quartz24-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quartz24-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/quartz24-io/hosts/quartz24-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quartz24-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/quartz24-io/vendors/quartz24-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quartz24-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://quartz24.io/for-agents/trust
- group: start
  title: ''
  type: Login
  url: https://quartz24.io/app/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://quartz24.io/for-agents/connect/developers
- group: auth
  href: https://artifacts.apis.io/quartz24-io/security/quartz24-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quartz24-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quartz24.io/
- group: docs
  title: ''
  type: Documentation
  url: https://quartz24.io/technology
- group: start
  title: ''
  type: GettingStarted
  url: https://quartz24.io/about
- group: operate
  title: ''
  type: Support
  url: https://quartz24.io/support/ticket
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quartz24.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quartz24.io/privacy
created: '2026-12-24'
description: Quartz/24 provides an intelligence network for traders, mentors, creators, firms, and trading desks. Their platform offers proof products, biometrics, and a suite of tools such as QuartzPass, ProofLink, SignalSeal, and AmberReplay to verify identities, transactions, and compliance. The service emphasizes open verification, hash‑only proof anchored on Base, and interoperable agent records, aiming to solve trust problems in financial markets.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/r9Rbz8Ewd3ZAUUTZhMBoQjTtRDy1/social-images/social-1787872105032-thumbnail.webp
layout: provider
modified: '2026-12-24'
name: Quartz/24 Proof
nav: Providers
network: true
overview: 'Quartz/24 Proof publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Finance, Identity, Verification, Trading, and Platform.


  The Quartz/24 Proof catalog on APIs.io includes 1 Spectral governance ruleset.


  Quartz/24 Proof''s developer surface includes API reference, documentation, getting-started guide, support, and 16 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Quartz/24 Proof API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: quartz24-io-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.41
      facet: regulatory
      mean: 20.6
      score: 17.9
      weight: 0.15
    base: 40.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.71
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 47.8
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Quartz/24 Proof Domain Security
  slug: quartz24-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quartz24-io
tags:
- Finance
- Identity
- Verification
- Trading
- Platform
website: https://quartz24.io/
---
