---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LaunchMyNFT Agentic Access
  operation_count: 3
  slug: launchmynft-io-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://launchmynft.io
  baseurl_source: declared
  description: Collections launched on LaunchMyNFT and their sale phases.
  name: LaunchMyNFT Collections API
  slug: launchmynft-io-collections-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/launchmynft-io/agentic-access/launchmynft-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/launchmynft-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/launchmynft-io/rules/launchmynft-io-rules.yml
  title: ''
  type: Spectral
  url: rules/launchmynft-io-rules.yml
- group: design
  href: https://artifacts.apis.io/launchmynft-io/json-ld/launchmynft-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/launchmynft-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/launchmynft-io/vocabulary/launchmynft-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/launchmynft-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/launchmynft-io/data-model/launchmynft-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/launchmynft-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/launchmynft-io/authentication/launchmynft-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launchmynft-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/launchmynft-io/errors/launchmynft-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/launchmynft-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/launchmynft-io/conformance/launchmynft-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/launchmynft-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/launchmynft-io/llms/launchmynft-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchmynft-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/launchmynft-io/mcp/launchmynft-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/launchmynft-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/launchmynft-io/well-known/launchmynft-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launchmynft-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/launchmynft-io/hosts/launchmynft-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/launchmynft-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/launchmynft-io/vendors/launchmynft-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/launchmynft-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launchmynft.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launchmynft.io/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.launchmynft.io/api/use-from-an-ai-agent
- group: docs
  title: ''
  type: Documentation
  url: https://docs.launchmynft.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.launchmynft.io
- group: auth
  href: https://artifacts.apis.io/launchmynft-io/security/launchmynft-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchmynft-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchmynft.io/
created: '2026-12-25'
description: LaunchMyNFT is a web‑based NFT launchpad that enables creators to launch NFT collections within minutes without writing code. Supporting multiple blockchains, it offers a no‑code interface, customizable minting pages, and integrated marketing tools. The platform aims to simplify NFT launches for artists, brands, and communities, providing a fast, scalable solution for minting, selling, and managing NFTs.
image: https://firebasestorage.googleapis.com/v0/b/launch-my-nft.appspot.com/o/og_image.png?alt=media&token=16990c9b-88d9-4d2d-be2e-767f0222249e
json_schemas:
- name: CollectionList
  property_count: 5
  slug: launchmynft-io-collection-list
- name: Collection
  property_count: 31
  slug: launchmynft-io-collection
- name: Phases
  property_count: 7
  slug: launchmynft-io-phases
jsonld:
- class_count: 6
  name: Launchmynft Io Context
  property_count: 51
  slug: launchmynft-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at launchmynft.io.
  name: LaunchMyNFT MCP Server
  slug: launchmynft-io-mcp-yml
modified: '2026-12-25'
name: LaunchMyNFT
nav: Providers
network: true
overview: 'LaunchMyNFT publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Collections API. Tagged areas include Company, NFT, Launchpad, Web3, and No-Code.


  The LaunchMyNFT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LaunchMyNFT''s developer surface includes authentication, getting-started guide, documentation, API reference, and 16 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: LaunchMyNFT API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: launchmynft-io-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 42.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: LaunchMyNFT Authentication
  slug: launchmynft-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LaunchMyNFT Domain Security
  slug: launchmynft-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: launchmynft-io
tags:
- Company
- NFT
- Launchpad
- Web3
- No-Code
website: https://launchmynft.io/
---
