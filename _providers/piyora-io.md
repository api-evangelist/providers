---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Piyora Agentic Access
  operation_count: 11
  slug: piyora-io-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://piyora.io
  baseurl_source: declared
  description: The Listings API from Piyora, for listings.
  name: Piyora Listings API
  slug: piyora-io-listings-api
- baseURL: https://piyora.io
  baseurl_source: declared
  description: The Tools API from Piyora, for tools.
  name: Piyora Tools API
  slug: piyora-io-tools-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/piyora-io/agentic-access/piyora-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/piyora-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/piyora-io/plans/piyora-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/piyora-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/piyora-io/rules/piyora-io-rules.yml
  title: ''
  type: Spectral
  url: rules/piyora-io-rules.yml
- group: design
  href: https://artifacts.apis.io/piyora-io/json-ld/piyora-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/piyora-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/piyora-io/vocabulary/piyora-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/piyora-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/piyora-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/piyora-io/data-model/piyora-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/piyora-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/piyora-io/cli/piyora-io-cli.yml
  title: ''
  type: CLI
  url: cli/piyora-io-cli.yml
- group: design
  href: https://artifacts.apis.io/piyora-io/conventions/piyora-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/piyora-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/piyora-io/authentication/piyora-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/piyora-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/piyora-io/lifecycle/piyora-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/piyora-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/piyora-io/errors/piyora-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/piyora-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/piyora-io/conformance/piyora-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/piyora-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/piyora-io/overlays/piyora-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/piyora-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/piyora-io/llms/piyora-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/piyora-io-llms.txt
- group: build
  href: https://artifacts.apis.io/piyora-io/mcp/piyora-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/piyora-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/piyora-io/mcp/piyora-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/piyora-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/piyora-io/hosts/piyora-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/piyora-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/piyora-io/packages/piyora-io-packages.yml
  title: ''
  type: SDKs
  url: packages/piyora-io-packages.yml
- group: build
  href: https://artifacts.apis.io/piyora-io/packages/piyora-io-packages.yml
  title: ''
  type: Packages
  url: packages/piyora-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/piyora-io/security/piyora-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piyora-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://piyora.io/
- group: docs
  title: ''
  type: Documentation
  url: https://piyora.io/docs
- group: operate
  title: ''
  type: Support
  url: https://piyora.io/contact
- group: start
  title: ''
  type: Login
  url: https://piyora.io/market?tool=account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://piyora.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://piyora.io/privacy
created: '2026-12-25'
description: Piyora is an AI-first online marketplace that connects people who have something to sell with people looking for it. Buyers search public listings for free by item, location and budget, compare offers or post requests, while sellers write listings on the web or have an assistant prepare them through Piyora's public REST API, MCP server or CLI, then review and approve before anything is published. Piyora is operated by AYC Global Gida Tarim Uluslararasi Ticaret Limited Sirketi of Ankara, Turkey.
image: https://piyora.io/share.png
json_schemas:
- name: Piyora Io Ai Tools
  property_count: 0
  slug: piyora-io-ai-tools
jsonld:
- class_count: 1
  name: Piyora Io Context
  property_count: 20
  slug: piyora-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at piyora.io over streamable HTTP; 11 tools listed.
  name: Piyora MCP Server
  slug: piyora-mcp-server
modified: '2026-12-25'
name: Piyora
nav: Providers
network: true
overview: 'Piyora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Listings API and Tools API. Tagged areas include Company, Marketplace, E-Commerce, Classifieds, and AI Agents.


  The Piyora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Piyora''s developer surface includes CLI, authentication, documentation, support, and 23 more developer resources.'
plans:
- name: Piyora Plans Pricing
  plan_count: 1
  slug: piyora-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Piyora Rate Limits
  slug: piyora-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Piyora API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 1
  slug: piyora-io-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 64.2
    catalog_earned_first_party: 8.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 43.6
    discoverability: 75.0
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
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Piyora Authentication
  slug: piyora-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Piyora Domain Security
  slug: piyora-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: piyora-find-and-compare-listings
  slug: piyora-io-find-and-compare-listings
  url: https://artifacts.apis.io/piyora-io/skills/piyora-io-find-and-compare-listings.md
- name: piyora-plan-local-purchase
  slug: piyora-io-plan-local-purchase
  url: https://artifacts.apis.io/piyora-io/skills/piyora-io-plan-local-purchase.md
- name: piyora-prepare-and-publish-listing
  slug: piyora-io-prepare-and-publish-listing
  url: https://artifacts.apis.io/piyora-io/skills/piyora-io-prepare-and-publish-listing.md
- name: piyora
  slug: piyora-io-provider-skill
  url: https://artifacts.apis.io/piyora-io/skills/piyora-io-provider-skill.md
- name: piyora-research-demand
  slug: piyora-io-research-demand
  url: https://artifacts.apis.io/piyora-io/skills/piyora-io-research-demand.md
slug: piyora-io
tags:
- Company
- Marketplace
- E-Commerce
- Classifieds
- AI Agents
- MCP
- Listings
- Search
website: https://piyora.io/
---
