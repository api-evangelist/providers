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
    agent_skills: partial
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Bancor Network REST API provides JSON endpoints for token, price, and pool information.
  name: Bancor Network REST API
  slug: bancor-network-rest-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.bancor.network/feed
- group: design
  href: https://artifacts.apis.io/bancorprotocol/conventions/bancorprotocol-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bancorprotocol-conventions.yml
- group: agent
  href: https://artifacts.apis.io/bancorprotocol/llms/bancorprotocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bancorprotocol-llms.txt
- group: agent
  href: https://artifacts.apis.io/bancorprotocol/well-known/bancorprotocol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bancorprotocol-well-known.yml
- group: other
  href: https://artifacts.apis.io/bancorprotocol/hosts/bancorprotocol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bancorprotocol-hosts.yml
- group: other
  href: https://artifacts.apis.io/bancorprotocol/vendors/bancorprotocol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bancorprotocol-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://support.bancor.network/resources/security
- group: auth
  href: https://artifacts.apis.io/bancorprotocol/security/bancorprotocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bancorprotocol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bancor.network
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bancor.network
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bancor.network/guides/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bancor.network/about-bancor-network/bancor-v3.md
- group: operate
  title: ''
  type: Support
  url: https://support.bancor.network
- group: company
  title: ''
  type: Blog
  url: https://blog.bancor.network
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bancorprotocol
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bancorprotocol/chainhilt-wallet
coverage:
  checked: '2026-09-27'
  detail: Documentation is available as markdown but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.bancor.network/guides/rest-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Bancorprotocol is a decentralized finance protocol that provides on‑chain liquidity, automated market making, and token conversion across multiple blockchains. Founded in 2017, Bancor enables users to trade assets instantly without order books, offering features like single‑sided liquidity provision, impermanent loss protection, and a suite of tools for developers to integrate on‑chain market infrastructure into their applications.
image: https://framerusercontent.com/assets/Ge6tkw9lQSaRvH2tTNsL5262xQ.png
layout: provider
modified: '2026-10-06'
name: Bancorprotocol
nav: Providers
network: true
overview: 'Bancorprotocol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Decentralized Finance, Liquidity, Automated Market Maker, Blockchain, and Token Conversion.


  Bancorprotocol''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 16.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 15.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bancorprotocol/bancorprotocol-2026-10-11T101517.png
security:
- kind: domain-security
  name: Bancorprotocol Domain Security
  slug: bancorprotocol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bancorprotocol
tags:
- Decentralized Finance
- Liquidity
- Automated Market Maker
- Blockchain
- Token Conversion
website: https://bancor.network
---
