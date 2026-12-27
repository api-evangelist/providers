---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/seoproai-co/plans/seoproai-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seoproai-co-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://seoproai.co/terms-conditions
- group: auth
  href: https://artifacts.apis.io/seoproai-co/authentication/seoproai-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seoproai-co-authentication.yml
- group: agent
  href: https://artifacts.apis.io/seoproai-co/llms/seoproai-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seoproai-co-llms.txt
- group: other
  href: https://artifacts.apis.io/seoproai-co/a2a/seoproai-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/seoproai-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/seoproai-co/mcp/seoproai-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seoproai-co-mcp.yml
- group: auth
  href: https://artifacts.apis.io/seoproai-co/well-known/seoproai-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seoproai-co-security.txt
- group: auth
  href: https://artifacts.apis.io/seoproai-co/well-known/seoproai-co-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seoproai-co-api-security.txt
- group: agent
  href: https://artifacts.apis.io/seoproai-co/well-known/seoproai-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seoproai-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/seoproai-co/hosts/seoproai-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seoproai-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/seoproai-co/vendors/seoproai-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seoproai-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seoproai.co/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seoproai.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://seoproai.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://seoproai.co/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://seoproai.co/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://seoproai.co/developers
- group: auth
  href: https://artifacts.apis.io/seoproai-co/security/seoproai-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seoproai-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seoproai-co/security/seoproai-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seoproai-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seoproai.co/
created: '2026-11-24'
description: SEOPro AI provides an autopilot SEO platform that uses AI to generate, publish, and index content across WordPress, Shopify, Webflow, Wix, HubSpot and other CMSs. It offers a $1 7‑day trial, automated keyword research, AI‑written articles, backlink exchange, and real‑time tracking of traffic and search impressions. The service claims to boost organic traffic while handling indexing via Google and Bing APIs, and includes tools for social posting and AI citation checking.
image: https://seoproai.co/seopro-preview-hero.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.seoproai.co.
  name: SEOPro AI MCP Server
  slug: seoproai-co-mcp-yml
modified: '2026-11-24'
name: SEOPro AI
nav: Providers
network: true
overview: 'SEOPro AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Automation, Content, and Marketing.


  SEOPro AI''s developer surface includes authentication, pricing, engineering blog, getting-started guide, API reference, and 15 more developer resources.'
plans:
- name: SEOPro AI Plans Pricing
  plan_count: 3
  slug: seoproai-co-plans-pricing
random_paper: 1
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 25.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SEOPro AI Authentication
  slug: seoproai-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SEOPro AI Domain Security
  slug: seoproai-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SEOPro AI Vulnerability Disclosure
  slug: seoproai-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: seoproai-co
tags:
- SEO
- Artificial Intelligence
- Automation
- Content
- Marketing
website: https://seoproai.co/
---
