---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ID ArtCraft Agentic Access
  operation_count: 15
  slug: idarti-com-agentic-access
  summary_line: 15 operations · 1 acting
api_count: 1
apis:
- baseURL: https://idarti.com
  baseurl_source: declared
  description: 'Public read-oriented REST API of idarti.com: Echoes of Aurelia stories, Aurelia sandbox threads and context, gallery images, AI Connect models, Web3 gateway (IPFS and a Solana JSON-RPC proxy) and heal'
  name: ID ArtCraft Public API
  slug: idarti-com-public-api
- description: Keyless public Model Context Protocol hub (Streamable HTTP) aggregating every ID ArtCraft MCP server, with tools named <server>_<tool>; each server is also reachable at https://mcp.idarti.com/<server>
  name: ID ArtCraft MCP Hub
  slug: idarti-com-mcp-hub
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/idarti-com/agentic-access/idarti-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/idarti-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/idarti-com/plans/idarti-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/idarti-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/idarti-com/rules/idarti-com-rules.yml
  title: ''
  type: Spectral
  url: rules/idarti-com-rules.yml
- group: design
  href: https://artifacts.apis.io/idarti-com/vocabulary/idarti-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/idarti-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/idarti-com/security/idarti-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/idarti-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/idarti-com/errors/idarti-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/idarti-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/idarti-com/conformance/idarti-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/idarti-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/idarti-com/llms/idarti-com-mcp-hub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idarti-com-mcp-hub-llms.txt
- group: agent
  href: https://artifacts.apis.io/idarti-com/llms/idarti-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idarti-com-llms.txt
- group: other
  href: https://artifacts.apis.io/idarti-com/a2a/idarti-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/idarti-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-studio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idarti-com-studio-security.txt
- group: auth
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-siem-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idarti-com-siem-security.txt
- group: auth
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idarti-com-security.txt
- group: auth
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-rotbot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idarti-com-rotbot-security.txt
- group: auth
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idarti-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-kyber-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idarti-com-kyber-security.txt
- group: auth
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-iot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idarti-com-iot-security.txt
- group: auth
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-estate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idarti-com-estate-security.txt
- group: auth
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-beacon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idarti-com-beacon-security.txt
- group: auth
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-atlas-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idarti-com-atlas-security.txt
- group: agent
  href: https://artifacts.apis.io/idarti-com/well-known/idarti-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idarti-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/idarti-com/hosts/idarti-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idarti-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/idarti-com/vendors/idarti-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idarti-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/idarti-com/security/idarti-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/idarti-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/idarti-com/security/idarti-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idarti-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://idarti.com/
- group: docs
  title: ''
  type: Documentation
  url: https://idarti.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://mcp.idarti.com/pricing.json
- group: operate
  title: ''
  type: Support
  url: https://idarti.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NubleX
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://idarti.com/privacy/rotbot
- group: commercial
  title: ''
  type: TermsOfService
  url: https://idarti.com/tos/rotbot
- group: company
  title: ''
  type: Blog
  url: https://idarti.com/stories/echoes
created: '2026-12-16'
description: 'ID ArtCraft is the Prague cybersecurity and art studio of Igor Dunaev (NubleX). It publishes a public, read-oriented REST API on idarti.com (Echoes of Aurelia stories, the Aurelia sandbox, the art gallery, a Web3 gateway with a Solana RPC proxy and IPFS, and security-lab health endpoints) and a keyless public MCP hub at mcp.idarti.com that aggregates its servers: Aurelia stories, Kyber NIS2/CRA readiness checks, FirmProof IoT device CVE ledger, BlueBeacon sanctioned-vessel watch, Prague rentals, Studio logo tools, Atlas map of Czech politics and business, Web3 address checks and ChainCrawler. A few heavy MCP tools are priced per call in USDC via x402 after a free daily allowance.'
image: https://idarti.com/og/home-en.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.idarti.com over streamable HTTP; 48 tools listed.
  name: ID ArtCraft MCP hub
  slug: id-artcraft-mcp-hub
modified: '2026-12-16'
name: ID ArtCraft
nav: Providers
network: true
overview: 'ID ArtCraft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API, and 1 more. Tagged areas include Company, MCP, Cybersecurity, Art, and Web3.


  The ID ArtCraft catalog on APIs.io includes 1 Spectral governance ruleset.


  ID ArtCraft''s developer surface includes documentation, pricing, support, engineering blog, and 29 more developer resources.'
plans:
- name: ID ArtCraft Plans Pricing
  plan_count: 18
  slug: idarti-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: ID ArtCraft API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: idarti-com-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 48.9
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ID ArtCraft Domain Security
  slug: idarti-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ID ArtCraft Vulnerability Disclosure
  slug: idarti-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: idarti-com
tags:
- Company
- MCP
- Cybersecurity
- Art
- Web3
- NIS2
- IoT Security
- Maritime
- x402
website: https://idarti.com/
---
