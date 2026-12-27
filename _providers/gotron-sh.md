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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.gotron.sh
  baseurl_source: declared
  description: 'GoTRON API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GoTRON API
  slug: gotron-sh-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/gotron-sh/rules/gotron-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/gotron-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/gotron-sh/vocabulary/gotron-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gotron-sh-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/gotron-sh/cli/gotron-sh-cli.yml
  title: ''
  type: CLI
  url: cli/gotron-sh-cli.yml
- group: auth
  href: https://artifacts.apis.io/gotron-sh/security/gotron-sh-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gotron-sh-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gotron-sh/conformance/gotron-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gotron-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gotron-sh/llms/gotron-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gotron-sh-llms.txt
- group: auth
  href: https://artifacts.apis.io/gotron-sh/well-known/gotron-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gotron-sh-security.txt
- group: auth
  href: https://artifacts.apis.io/gotron-sh/well-known/gotron-sh-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gotron-sh-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/gotron-sh/well-known/gotron-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gotron-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/gotron-sh/hosts/gotron-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gotron-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/gotron-sh/vendors/gotron-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gotron-sh-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/fbsobreira/gotron-sdk/releases
- group: auth
  href: https://artifacts.apis.io/gotron-sh/security/gotron-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gotron-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gotron-sh/security/gotron-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gotron-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gotron.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://gotron.sh/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://gotron.sh/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://gotron.sh/docs/installation
created: '2026-11-10'
description: GoTRON provides a comprehensive Go toolkit for interacting with the TRON blockchain. The SDK enables developers to build wallets, exchanges, trading bots, staking services, and other blockchain automation solutions. It offers high‑performance gRPC transport, HD wallet derivation, hardware signing support, and integration with AI agents via MCP. Documentation includes installation guides, API reference, examples, and comparison with other TRON libraries.
image: https://gotron.sh/og-image.png
layout: provider
modified: '2026-11-10'
name: GoTRON
nav: Providers
network: true
overview: 'GoTRON is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Go, SDK, and TRON.


  The GoTRON catalog on APIs.io includes 1 Spectral governance ruleset.


  GoTRON''s developer surface includes CLI, changelog, documentation, API reference, getting-started guide, and 13 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: GoTRON API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: gotron-sh-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 22.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.02
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 27.9
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gotron-sh/gotron-sh-2026-12-08T212954.png
security:
- kind: domain-security
  name: GoTRON Domain Security
  slug: gotron-sh-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: GoTRON Vulnerability Disclosure
  slug: gotron-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gotron-sh
tags:
- Company
- Blockchain
- Go
- SDK
- TRON
website: https://gotron.sh/
---
