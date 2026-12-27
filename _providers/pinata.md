---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Pinata Agentic Access
  operation_count: 5
  slug: pinata-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: REST API for uploading, listing, organizing, and deleting files pinned to IPFS or stored privately. Supports public and private (Submarine) modes, signed URLs, and Groups.
  name: Pinata Files API
  slug: files-api
- description: Implementation of the IPFS Pinning Service API standard for compatibility with go-ipfs / kubo and js-ipfs clients.
  name: Pinata IPFS Pinning Service API
  slug: pinning-service-api
- description: Dedicated IPFS HTTP gateway endpoint per account for content retrieval with custom subdomain, access controls, and analytics.
  name: Pinata Dedicated Gateway
  slug: gateway-api
- description: REST API for organizing CIDs into named Groups with bulk add/remove operations.
  name: Pinata Groups API
  slug: groups-api
- baseURL: https://api.pinata.cloud/v3
  baseurl_source: declared
  description: Test API credentials.
  name: Pinata Auth API
  slug: pinata-auth-api
- baseURL: https://api.pinata.cloud/v3
  baseurl_source: declared
  description: Upload, list, and manage pinned files.
  name: Pinata Files API
  slug: pinata-files-api
artifact_total: 17
collections:
- collection_type: open
  name: Pinata Auth API
  slug: open-pinata-auth-api
- collection_type: open
  name: Pinata Auth Files API
  slug: open-pinata-files-api
- collection_type: open
  name: Pinata API
  slug: open-pinata
common:
- group: other
  href: https://artifacts.apis.io/pinata/capabilities/pinata-capability-edges.yml
  title: Pinata Business Capability Map
  type: CapabilityMap
  url: capabilities/pinata-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pinata/agentic-access/pinata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pinata/security/pinata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pinata/authentication/pinata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinata-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PinataCloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pinatacloud
- group: company
  title: ''
  type: Website
  url: https://pinata.cloud/
- group: commercial
  href: https://artifacts.apis.io/pinata/plans/pinata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pinata/rate-limits/pinata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pinata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pinata/finops/pinata-finops.yml
  title: ''
  type: FinOps
  url: finops/pinata-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.pinata.cloud/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://pinata.cloud/blog/rss/
created: '2026-05-08'
description: Pinata is an IPFS pinning and dedicated-gateway provider with a Files API, IPFS Pinning Service API, dedicated Gateways, Groups, and Workspaces. Built around IPFS CIDs with JWT-authenticated REST APIs and an SDK.
finops:
- has_sources: true
  method: generated
  name: Pinata Finops
  primary_unit: ''
  service_category: Web3
  slug: pinata-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pinata.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.pinata.cloud over HTTP; 3 tools listed.
  name: Pinata MCP Server
  slug: pinata
modified: '2026-05-08'
name: Pinata
nav: Providers
network: true
overview: 'Pinata publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Files API, and 4 more. Tagged areas include Web3, IPFS, Storage, and Gateways.


  The Pinata catalog on APIs.io includes 1 Spectral governance ruleset.


  Pinata''s developer surface includes authentication, engineering blog, and 10 more developer resources.'
plans:
- name: Pinata Plans Pricing
  plan_count: 5
  slug: pinata-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Pinata Rate Limits
  slug: pinata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Pinata API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: pinata-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 57.3
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pinata/pinata-2026-06-20T191714.png
security:
- kind: authentication
  name: Pinata Authentication
  slug: pinata-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pinata Domain Security
  slug: pinata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pinata
tags:
- Web3
- IPFS
- Storage
- Gateways
website: https://pinata.cloud/
---
