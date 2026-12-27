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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Protoperfect Labs Agentic Access
  operation_count: 3
  slug: protoperfect-io-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://protoperfect.io/api
  baseurl_source: declared
  description: Document and content rendering endpoints.
  name: Protoperfect Labs Content API
  slug: protoperfect-io-content-api
- baseURL: https://protoperfect.io/api
  baseurl_source: declared
  description: Runtime and platform diagnostics.
  name: Protoperfect Labs Platform API
  slug: protoperfect-io-platform-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/protoperfect-io/agentic-access/protoperfect-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/protoperfect-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/protoperfect-io/rules/protoperfect-io-rules.yml
  title: ''
  type: Spectral
  url: rules/protoperfect-io-rules.yml
- group: design
  href: https://artifacts.apis.io/protoperfect-io/vocabulary/protoperfect-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/protoperfect-io-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/protoperfect-io/security/protoperfect-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/protoperfect-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/protoperfect-io/errors/protoperfect-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/protoperfect-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/protoperfect-io/conformance/protoperfect-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/protoperfect-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/protoperfect-io/llms/protoperfect-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/protoperfect-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/protoperfect-io/well-known/protoperfect-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/protoperfect-io-security.txt
- group: agent
  href: https://artifacts.apis.io/protoperfect-io/well-known/protoperfect-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/protoperfect-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/protoperfect-io/hosts/protoperfect-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/protoperfect-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/protoperfect-io/vendors/protoperfect-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/protoperfect-io-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://protoperfect.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/protoperfect-io/security/protoperfect-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/protoperfect-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/protoperfect-io/security/protoperfect-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protoperfect-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://protoperfect.io/
- group: docs
  title: ''
  type: Documentation
  url: https://protoperfect.io/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://protoperfect.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://protoperfect.io/terms
created: '2026-11-22'
description: Protoperfect Labs is an AI research, design and development studio focused on human‑centered artificial intelligence. It builds research systems, studios, and games that explore agency, ownership, and safe AI deployment. The company offers documentation, privacy policies, and contact channels, and publishes research papers on warranted agency, model infrastructure, and owned intelligence.
image: https://protoperfect.io/og/home.jpg
layout: provider
modified: '2026-11-22'
name: Protoperfect Labs
nav: Providers
network: true
overview: 'Protoperfect Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Content API and Platform API. Tagged areas include Artificial Intelligence, Research, Development, Human-Centered, and Studio.


  The Protoperfect Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Protoperfect Labs'' developer surface includes API reference, documentation, and 16 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Protoperfect Labs API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: protoperfect-io-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 34.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 48.7
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Protoperfect Labs Domain Security
  slug: protoperfect-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Protoperfect Labs Vulnerability Disclosure
  slug: protoperfect-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: protoperfect-io
tags:
- Artificial Intelligence
- Research
- Development
- Human-Centered
- Studio
website: https://protoperfect.io/
---
