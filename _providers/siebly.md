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
    agent_skills: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Browse Siebly trading-system reference pages for glossary terms, execution modes, exchange state, runtime workflows, WebSocket behavior, and AI-agent guidance.
  name: Siebly Trading System API
  slug: siebly-trading-system-api
- description: 'Siebly API as documented publicly: 195 operations. Contract generated from the documentation by API Evangelist (2026-11-03); not the provider''s own document.'
  name: Siebly API
  slug: siebly-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/siebly/rules/siebly-rules.yml
  title: ''
  type: Spectral
  url: rules/siebly-rules.yml
- group: design
  href: https://artifacts.apis.io/siebly/vocabulary/siebly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/siebly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/siebly/conformance/siebly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/siebly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/siebly/llms/siebly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siebly-llms.txt
- group: auth
  href: https://artifacts.apis.io/siebly/well-known/siebly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/siebly-security.txt
- group: agent
  href: https://artifacts.apis.io/siebly/well-known/siebly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/siebly-well-known.yml
- group: other
  href: https://artifacts.apis.io/siebly/hosts/siebly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siebly-hosts.yml
- group: other
  href: https://artifacts.apis.io/siebly/vendors/siebly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/siebly-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://siebly.io/security
- group: build
  title: ''
  type: SDKs
  url: https://siebly.io/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sieblyio
- group: operate
  title: ''
  type: ChangeLog
  url: https://siebly.io/releases
- group: docs
  title: ''
  type: APIReference
  url: https://siebly.io/reference
- group: auth
  href: https://artifacts.apis.io/siebly/security/siebly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/siebly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/siebly/security/siebly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siebly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siebly.io
- group: docs
  title: ''
  type: Documentation
  url: https://siebly.io/sdk/binance/javascript
- group: operate
  title: ''
  type: Support
  url: https://siebly.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siebly.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siebly.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://siebly.io/blog
- group: commercial
  href: https://artifacts.apis.io/siebly/terms/siebly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/siebly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/siebly/privacy/siebly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/siebly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/siebly/eligibility/siebly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/siebly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/siebly/ai-preferences/siebly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/siebly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/siebly/data-license/siebly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/siebly-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sieblyio/agent-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://siebly.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://siebly.io/.well-known/skills/index.json
coverage:
  checked: '2026-11-03'
  detail: Documentation is provided as markdown pages without a machine‑readable OpenAPI, GraphQL, or AsyncAPI spec.
  evidence:
  - status: 200
    url: https://siebly.io/reference.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Siebly provides JavaScript, Node.js, and TypeScript SDKs for major cryptocurrency exchanges such as Binance, Bybit, OKX, Gate, Bitget, KuCoin, Coinbase, Kraken, HTX, and Hyperliquid. The platform offers REST and WebSocket API integrations, comprehensive documentation, examples, and release notes, enabling developers to build trading applications quickly and securely.
image: https://siebly.io/wideLogoBannerSieblyLight2.png
layout: provider
modified: '2026-11-03'
name: Siebly
nav: Providers
network: true
overview: 'Siebly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SDK, Cryptocurrency, JavaScript, TypeScript, and Exchange.


  The Siebly catalog on APIs.io includes 1 Spectral governance ruleset.


  Siebly''s developer surface includes changelog, API reference, documentation, support, engineering blog, and 24 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Siebly API Rules
  rule_count: 24
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 4
  slug: siebly-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 20.6
      score: 30.4
      weight: 0.15
    base: 29.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 9.5
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Siebly Domain Security
  slug: siebly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Siebly Vulnerability Disclosure
  slug: siebly-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: siebly
tags:
- SDK
- Cryptocurrency
- JavaScript
- TypeScript
- Exchange
website: https://siebly.io
---
