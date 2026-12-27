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
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-facing shopping surface for the moodytiger Shopify store implemented with the Universal Commerce Protocol (UCP). Agents discover capabilities at /.well-known/ucp and transact (catalog search, ca
  name: moodytiger UCP Commerce (MCP)
  slug: moodytiger-ucp-commerce-mcp
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://moodytiger.com/blogs/journal
- group: company
  title: ''
  type: BlogRSS
  url: https://moodytiger.com/blogs/journal.atom
- group: company
  title: ''
  type: Website
  url: https://moodytiger.com
- group: agent
  href: https://artifacts.apis.io/moodytiger/well-known/moodytiger-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moodytiger-well-known.yml
- group: agent
  href: https://artifacts.apis.io/moodytiger/mcp/moodytiger-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moodytiger-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moodytiger/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/moodytiger/llms/moodytiger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moodytiger-llms.txt
- group: auth
  href: https://artifacts.apis.io/moodytiger/security/moodytiger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moodytiger-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://moodytiger.com/agents.md
- group: company
  title: ''
  type: Blog
  url: https://moodytiger.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://moodytiger.com/pages/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moodytiger.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moodytiger.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/moodytiger/terms/moodytiger-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moodytiger-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moodytiger/privacy/moodytiger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moodytiger-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moodytiger/eligibility/moodytiger-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moodytiger-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moodytiger/ai-preferences/moodytiger-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moodytiger-ai-preferences.yml
created: '2026-07-17'
description: 'moodytiger is a technology-driven, design-led activewear brand for kids, offering leggings, shorts, tees, skirts and outerwear for boys and girls. Surfaced as a portfolio company of Qiming Venture Partners, its direct-to-consumer storefront runs on Shopify at moodytiger.com. The store has no bespoke first-party developer API, but it does expose a modern agent-native commerce surface: a published Universal Commerce Protocol (UCP, ucp.dev) MCP shopping endpoint, an /agents.md agent-instructions document mirrored at /llms.txt, and Shopify Customer Account OIDC discovery under /.well-known/. This profile captures those verifiable agent and well-known surfaces.'
image: http://moodytiger.com/cdn/shop/files/1200_628.jpg?v=1684201715
layout: provider
mcp_servers:
- description: Remote MCP server at moodytiger.com over HTTP; 5 tools listed.
  name: moodytiger UCP Shopping
  slug: moodytiger-ucp-shopping
modified: '2026-10-06'
name: moodytiger
nav: Providers
network: true
overview: 'moodytiger is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Apparel, and Kids Activewear.


  moodytiger''s developer surface includes engineering blog, documentation, support, and 14 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 18.3
  provenance:
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moodytiger/moodytiger-2026-08-07T184237.png
security:
- kind: domain-security
  name: moodytiger Domain Security
  slug: moodytiger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moodytiger
tags:
- Company
- Retail
- E-Commerce
- Apparel
- Kids Activewear
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://moodytiger.com
---
