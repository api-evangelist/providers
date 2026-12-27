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
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ophis Agentic Access
  operation_count: 1
  slug: ophis-fi-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://swap.ophis.fi
  baseurl_source: declared
  description: The Intent API from Ophis — 1 operation(s) for intent.
  name: Ophis Intent API
  slug: ophis-fi-intent-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/ophis-fi/agentic-access/ophis-fi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ophis-fi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ophis-fi/rules/ophis-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/ophis-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/ophis-fi/json-ld/ophis-fi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ophis-fi-context.jsonld
- group: design
  href: https://artifacts.apis.io/ophis-fi/vocabulary/ophis-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ophis-fi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ophis-fi/data-model/ophis-fi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ophis-fi-data-model.yml
- group: build
  href: https://artifacts.apis.io/ophis-fi/cli/ophis-fi-cli.yml
  title: ''
  type: CLI
  url: cli/ophis-fi-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ophis-fi/ophis/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/ophis-fi/errors/ophis-fi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ophis-fi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ophis-fi/conformance/ophis-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ophis-fi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ophis-fi/llms/ophis-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ophis-fi-llms.txt
- group: auth
  href: https://artifacts.apis.io/ophis-fi/well-known/ophis-fi-swap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ophis-fi-swap-security.txt
- group: auth
  href: https://artifacts.apis.io/ophis-fi/well-known/ophis-fi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ophis-fi-security.txt
- group: auth
  href: https://artifacts.apis.io/ophis-fi/well-known/ophis-fi-robinhood-mainnet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ophis-fi-robinhood-mainnet-security.txt
- group: auth
  href: https://artifacts.apis.io/ophis-fi/well-known/ophis-fi-optimism-mainnet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ophis-fi-optimism-mainnet-security.txt
- group: auth
  href: https://artifacts.apis.io/ophis-fi/well-known/ophis-fi-explorer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ophis-fi-explorer-security.txt
- group: auth
  href: https://artifacts.apis.io/ophis-fi/well-known/ophis-fi-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ophis-fi-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/ophis-fi/well-known/ophis-fi-business-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ophis-fi-business-security.txt
- group: agent
  href: https://artifacts.apis.io/ophis-fi/well-known/ophis-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ophis-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/ophis-fi/hosts/ophis-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ophis-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/ophis-fi/vendors/ophis-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ophis-fi-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.ophis.fi/status
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ophis-fi/ophis/tree/main/packages/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ophis-fi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ophis.fi/getting-started
- group: auth
  href: https://artifacts.apis.io/ophis-fi/security/ophis-fi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ophis-fi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ophis-fi/security/ophis-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ophis-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ophis.fi/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ophis.fi/
- group: docs
  title: ''
  type: APIReference
  url: https://ophis.fi/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://ophis.fi/pricing/
- group: company
  title: ''
  type: Blog
  url: https://ophis.fi/blog/
- group: operate
  title: ''
  type: Support
  url: https://ophis.fi/security/
created: '2026-11-20'
description: Ophis is a multichain DEX aggregator offering MEV-protected swaps for agents and tokenized assets. It enables users to trade stablecoins and tokenized stocks securely through its intent‑based platform, providing SDKs, APIs, and a marketplace for private trading. The service supports cross‑chain transfers, AI‑agent integrations, and offers comprehensive documentation, pricing details, and a developer portal for building on the Ophis ecosystem.
image: https://ophis.fi/og-image.png
json_schemas:
- name: IntentRequest
  property_count: 1
  slug: ophis-fi-intent-request
- name: IntentSuccess
  property_count: 2
  slug: ophis-fi-intent-success
jsonld:
- class_count: 5
  name: Ophis Fi Context
  property_count: 11
  slug: ophis-fi-context
layout: provider
modified: '2026-11-20'
name: Ophis
nav: Providers
network: true
overview: 'Ophis publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Intent API. Tagged areas include Company, Decentralized Exchange, MEV, Multi-Chain, and Swap.


  The Ophis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ophis'' developer surface includes CLI, getting-started guide, documentation, API reference, pricing, engineering blog, support, and 25 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Ophis API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: ophis-fi-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 20.6
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.68
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 51.2
    discoverability: 91.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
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
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Ophis Domain Security
  slug: ophis-fi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ophis Vulnerability Disclosure
  slug: ophis-fi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ophis-fi
tags:
- Company
- Decentralized Exchange
- MEV
- Multi-Chain
- Swap
website: https://ophis.fi/
---
