---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Credit-based REST API giving programmatic access to IQFluence creator data across Instagram, TikTok and YouTube: creator search, profile and audience enrichment, audience overlap for two to nine creat'
  name: IQFluence Influencer Marketing API
  slug: influencer-marketing-api
- description: Remote Model Context Protocol server (Streamable HTTP) that lets Claude, ChatGPT, Codex, Cursor and other MCP clients search IQFluence creators, open audience reports with fake-follower checks, compar
  name: IQFluence MCP Server
  slug: mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/iqfluence-io/plans/iqfluence-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iqfluence-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/iqfluence-io/conventions/iqfluence-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iqfluence-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/iqfluence-io/authentication/iqfluence-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iqfluence-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/iqfluence-io/conformance/iqfluence-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iqfluence-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iqfluence-io/llms/iqfluence-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iqfluence-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/iqfluence-io/well-known/iqfluence-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iqfluence-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/iqfluence-io/hosts/iqfluence-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iqfluence-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/iqfluence-io/integrations/iqfluence-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/iqfluence-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/iqfluence-io/vendors/iqfluence-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/iqfluence-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iqfluence-io/security/iqfluence-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iqfluence-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iqfluence.io/
- group: docs
  title: ''
  type: Documentation
  url: https://iqfluence.io/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://iqfluence.io/public/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://iqfluence.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://iqfluence.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://iqfluence.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iqfluence.io/public/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iqfluence.io/public/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iqfluence
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://iqfluence.io/public/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://iqfluence.io/docs/mcp
created: '2026-12-25'
description: IQFluence is a B2B influencer marketing platform and creator-data provider, operated by Ritmos Austeros - Unipessoal LDA (Cascais, Portugal), for discovering, vetting, planning with, contacting and monitoring creators across Instagram, TikTok and YouTube. It offers a credit-based Influencer Marketing API for creator discovery, profile and audience enrichment, audience overlap, contact enrichment and campaign reporting, and a remote OAuth-protected MCP server that lets AI assistants search creators and open audience reports.
image: https://iqfluence.io/assets/images/og/img_og_main.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.iqfluence.io over streamable HTTP requiring OAuth; 16 tools listed.
  name: IQFluence MCP
  slug: io-iqfluence-mcp
modified: '2026-12-25'
name: IQFluence
nav: Providers
network: true
overview: 'IQFluence is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Creator Data, Social Media, and Marketing.


  IQFluence''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: IQFluence Mcp Plans
  plan_count: 2
  slug: iqfluence-io-mcp-plans
- name: IQFluence Plans Pricing
  plan_count: 5
  slug: iqfluence-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: IQFluence Rate Limits
  slug: iqfluence-io-rate-limits
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: IQFluence Authentication
  slug: iqfluence-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: IQFluence Domain Security
  slug: iqfluence-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iqfluence-io
tags:
- Company
- Influencer Marketing
- Creator Data
- Social Media
- Marketing
- MCP
- Instagram
- TikTok
- YouTube
website: https://iqfluence.io/
---
