---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Self.ID Agentic Access
  operation_count: 10
  slug: self-id-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- description: Read and write DID identity records in browser environments. Exports WebClient and SelfID classes enabling Ethereum-based authentication via 3ID Connect, then get/set/merge operations on records (basi
  name: Self.ID Web API
  slug: selfid-web-api
- description: React hooks and utilities for Ceramic-based DID authentication and record interactions. Provides useViewerRecord, usePublicRecord, useViewerConnection, and related hooks so React applications can conn
  name: Self.ID React API
  slug: selfid-react-api
- description: Highest-level React framework abstraction for decentralized identity apps built on Ceramic. Wraps the core, web, and react packages into a single Provider + hooks surface (useViewerConnection, useView
  name: Self.ID Framework API
  slug: selfid-framework-api
- baseURL: https://gateway.ceramic.network
  baseurl_source: declared
  description: Apply commits to existing streams and retrieve stream commit history
  name: Self.ID Commits API
  slug: self-id-commits-api
- baseURL: https://gateway.ceramic.network
  baseurl_source: declared
  description: Batch-load multiple streams in a single request
  name: Self.ID Multiqueries API
  slug: self-id-multiqueries-api
- baseURL: https://gateway.ceramic.network
  baseurl_source: declared
  description: Node health and configuration information
  name: Self.ID Node API
  slug: self-id-node-api
- baseURL: https://gateway.ceramic.network
  baseurl_source: declared
  description: Manage persistent pinning of streams on the local node
  name: Self.ID Pins API
  slug: self-id-pins-api
- baseURL: https://gateway.ceramic.network
  baseurl_source: declared
  description: Create and load Ceramic streams by StreamID or CommitID
  name: Self.ID Streams API
  slug: self-id-streams-api
artifact_total: 26
collections:
- collection_type: open
  name: Ceramic HTTP Commits API
  slug: open-self-id-commits-api
- collection_type: open
  name: Ceramic HTTP Commits Multiqueries API
  slug: open-self-id-multiqueries-api
- collection_type: open
  name: Ceramic HTTP Commits Node API
  slug: open-self-id-node-api
- collection_type: open
  name: Ceramic HTTP Commits Pins API
  slug: open-self-id-pins-api
- collection_type: open
  name: Ceramic HTTP Commits Streams API
  slug: open-self-id-streams-api
common:
- group: commercial
  href: https://artifacts.apis.io/self-id/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/self-id/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/self-id/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/self-id/agentic-access/self-id-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/self-id-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/self-id/security/self-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/self-id-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.ceramic.network/feed/
description: Self.ID is a Ceramic-based decentralized identity framework providing SDK packages and REST-compatible APIs for managing DID profiles, verifiable credentials, and self-sovereign identity data on the Ceramic network. It supports Ethereum-based authentication via 3ID Connect and enables reading and writing identity records such as basic profiles, linked crypto accounts, and linked Web2 accounts. The SDK is organized in layered packages (core, web, react, framework) targeting both Node.js and browser environments.
examples:
- key_count: 10
  name: Basic Profile Example
  slug: basic-profile-example
- key_count: 3
  name: Create Stream Request
  slug: create-stream-request
- key_count: 1
  name: Multiquery Request
  slug: multiquery-request
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://self.id/favicon.ico
json_schemas:
- name: AlsoKnownAs
  property_count: 1
  slug: also-known-as
- name: BasicProfile
  property_count: 11
  slug: basic-profile
- name: CryptoAccounts
  property_count: 0
  slug: crypto-accounts
jsonld:
- class_count: 0
  name: Self Id Context
  property_count: 7
  slug: self-id-context
layout: provider
modified: '2026-06-14'
name: Self.ID
nav: Providers
network: true
overview: 'Self.ID publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Commits API, Multiqueries API, Node API, and 5 more. Tagged areas include Decentralized Identity, DID, Ceramic, Self-Sovereign Identity, and Web3.


  The Self.ID catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Self.ID''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 36
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Self.ID — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: self-id-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 53.7
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 22.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/self-id/self-id-2026-06-20T193640.png
security:
- kind: domain-security
  name: Self.ID Domain Security
  slug: self-id-domain-security
  summary_line: TLSv1.3
slug: self-id
tags:
- Decentralized Identity
- DID
- Ceramic
- Self-Sovereign Identity
- Web3
- Verifiable Credentials
- Blockchain
website: https://self.id
---
