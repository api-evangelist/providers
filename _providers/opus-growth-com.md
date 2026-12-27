---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: API for Opus Growth platform, documented at the developer portal.
  name: Opus Growth API
  slug: opus-growth-api
- description: Opus Growth API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Opus Growth API
  slug: opus-growth-com-api
- description: 'Remote streamable-HTTP MCP server (OAuth sign-in) exposing read and write tools for managing ad accounts, campaigns, keywords, budgets, reporting, SEO and measurement across nine ad platforms. Listed '
  name: Opus Growth MCP Server
  slug: opus-growth-mcp-server
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/well-known/opus-growth-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opus-growth-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/well-known/opus-growth-com-googleads-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opus-growth-com-googleads-security.txt
- group: design
  href: https://artifacts.apis.io/opus-growth-com/rules/opus-growth-com-rules.yml
  title: ''
  type: Spectral
  url: rules/opus-growth-com-rules.yml
- group: design
  href: https://artifacts.apis.io/opus-growth-com/json-ld/opus-growth-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opus-growth-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/opus-growth-com/vocabulary/opus-growth-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opus-growth-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opus-growth-com/data-model/opus-growth-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opus-growth-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/opus-growth-com/conformance/opus-growth-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opus-growth-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/opus-growth-com/integrations/opus-growth-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opus-growth-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/opus-growth-com/plans/opus-growth-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opus-growth-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/security/opus-growth-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/opus-growth-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/opus-growth-com/llms/opus-growth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opus-growth-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/well-known/opus-growth-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opus-growth-com-security.txt
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/well-known/opus-growth-com-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opus-growth-com-platform-security.txt
- group: agent
  href: https://artifacts.apis.io/opus-growth-com/well-known/opus-growth-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opus-growth-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/opus-growth-com/hosts/opus-growth-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opus-growth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/opus-growth-com/vendors/opus-growth-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opus-growth-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opus-growth.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opus-growth.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://opus-growth.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.opus-growth.com/docs
- group: company
  title: ''
  type: Blog
  url: https://opus-growth.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://opus-growth.com/blog/how-to-connect-google-ads-to-claude-or-chatgpt/
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/security/opus-growth-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opus-growth-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opus-growth-com/security/opus-growth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opus-growth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opus-growth.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opusgrowth
- group: start
  title: ''
  type: MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=opus-growth
created: '2026-11-20'
description: 'Opus Growth is a hosted MCP connector for ad platforms: it lets marketers manage Google Ads, Meta Ads, Microsoft Advertising, LinkedIn Ads, TikTok Ads, ChatGPT Ads, Apple Ads, Snapchat Ads and Reddit Ads from ChatGPT, Claude, Grok and other MCP clients, comparing campaign performance, reviewing search terms, managing budgets and auditing accounts through a remote OAuth-protected MCP server listed in the Official MCP Registry as com.opus-growth/mcp.'
image: https://opus-growth.com/og/home.png
json_schemas:
- name: PatchAdsquadsAdsquadidAdsIdRequest
  property_count: 2
  slug: opus-growth-com-patch-adsquads-adsquadid-ads-id-request
- name: PostAdAccountsAdaccountidAdsRequest
  property_count: 1
  slug: opus-growth-com-post-ad-accounts-adaccountid-ads-request
- name: PostAdaccountsIdMediaRequest
  property_count: 1
  slug: opus-growth-com-post-adaccounts-id-media-request
- name: PostMediaIdUploadRequest
  property_count: 1
  slug: opus-growth-com-post-media-id-upload-request
jsonld:
- class_count: 4
  name: Opus Growth Com Context
  property_count: 4
  slug: opus-growth-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.opus-growth.com requiring OAuth; 681 tools listed.
  name: Opus Growth MCP Server
  slug: opus-growth-mcp-server
modified: '2026-12-19'
name: Opus Growth
nav: Providers
network: true
overview: 'Opus Growth is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Artificial Intelligence, Marketing, Software-as-a-Service, and Platform.


  The Opus Growth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Opus Growth''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 23 more developer resources.'
plans:
- name: Opus Growth Plans Pricing
  plan_count: 4
  slug: opus-growth-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Opus Growth API Rules
  rule_count: 34
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 1
  slug: opus-growth-com-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 33.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.1
    developer_ergonomics: 23.3
    discoverability: 81.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opus Growth Domain Security
  slug: opus-growth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opus Growth Vulnerability Disclosure
  slug: opus-growth-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: opus-growth-com
tags:
- Advertising
- Artificial Intelligence
- Marketing
- Software-as-a-Service
- Platform
- Company
website: https://opus-growth.com/
---
