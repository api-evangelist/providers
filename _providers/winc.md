---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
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
    mcp_server: platform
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agentic-commerce API for the Winc storefront, implemented via the Shopify-native Universal Commerce Protocol (UCP). Agents discover capabilities at /.well-known/ucp and call commerce tools over the MC
  name: Winc UCP Commerce MCP
  slug: winc-ucp-commerce-mcp
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/winc/security/winc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/winc-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.winc.com/blogs/the-winc-blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.winc.com/blogs/the-winc-blog.atom
- group: company
  title: ''
  type: Website
  url: https://winc.com
- group: agent
  href: https://artifacts.apis.io/winc/mcp/winc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/winc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/winc/llms/winc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/winc-llms.txt
- group: agent
  href: https://artifacts.apis.io/winc/well-known/winc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/winc-well-known.yml
- group: auth
  href: https://artifacts.apis.io/winc/authentication/winc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/winc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/winc/scopes/winc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/winc-scopes.yml
- group: design
  href: https://artifacts.apis.io/winc/conformance/winc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/winc-conformance.yml
- group: design
  href: https://artifacts.apis.io/winc/conventions/winc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/winc-conventions.yml
- group: agent
  href: https://artifacts.apis.io/winc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.winc.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.winc.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/winc/terms/winc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/winc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/winc/privacy/winc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/winc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/winc/eligibility/winc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/winc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/winc/data-license/winc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/winc-data-license.yml
created: '2026-07-17'
description: 'Winc is a direct-to-consumer online wine club and retailer (winc.com) offering curated, personalized wine subscriptions and single-bottle purchases matched to a member''s palate profile. The winc.com storefront runs on Shopify and exposes a modern agentic-commerce surface: a hosted UCP (Universal Commerce Protocol) MCP endpoint, Shopify Customer Account API authentication (OpenID Connect), and published /llms.txt and /agents.md agent instructions that let AI shopping assistants discover the catalog, build carts, and drive buyer-approved checkout. Originally surfaced as a VC portfolio company and enriched from its public agent-facing surface by the API Evangelist enrichment pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/winc.png
layout: provider
mcp_servers:
- description: Winc (winc.com) exposes a hosted, remote Model Context Protocol (MCP) server for agent-driven commerce, implemented via the Shopify-native Universal Commerce Protocol (UCP). Agents discover capabiliti
  name: Winc UCP Commerce MCP Server
  slug: winc-ucp-commerce-mcp-server
modified: '2026-10-06'
name: Winc
nav: Providers
network: true
overview: 'Winc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wine, E-Commerce, Retail, and Subscription.


  Winc''s developer surface includes engineering blog, authentication, and 16 more developer resources.'
random_paper: 33
scopes:
- name: Winc Scopes
  scope_count: 4
  slug: winc-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 18.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.55
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.7
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 20.6
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/winc/winc-2026-09-02T170754.png
security:
- kind: authentication
  name: Winc Authentication
  slug: winc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Winc Domain Security
  slug: winc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: winc-buy-wine
  slug: winc-buy-wine
  url: https://artifacts.apis.io/winc/skills/winc-buy-wine.md
slug: winc
tags:
- Company
- Wine
- E-Commerce
- Retail
- Subscription
- Agentic Commerce
- MCP
- Shopify
- Universal Commerce Protocol
website: https://winc.com
---
