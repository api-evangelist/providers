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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP, OAuth 2.0 with PKCE and dynamic client registration) that lets AI assistants such as Claude, ChatGPT and Gemini query and manage marketing and analytics data
  name: Caybl MCP Server
  slug: caybl-mcp-server
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/caybl-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/caybl-ai/authentication/caybl-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/caybl-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/caybl-ai/mcp/caybl-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/caybl-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/caybl-ai/integrations/caybl-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/caybl-ai-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/caybl-ai/plans/caybl-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/caybl-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/caybl-ai/llms/caybl-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caybl-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/caybl-ai/well-known/caybl-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caybl-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/caybl-ai/hosts/caybl-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/caybl-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/caybl-ai/vendors/caybl-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/caybl-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://caybl.ai/support
- group: auth
  title: ''
  type: Security
  url: https://caybl.ai/security
- group: start
  title: ''
  type: Login
  url: https://caybl.ai/login
- group: company
  title: ''
  type: Blog
  url: https://caybl.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://caybl.ai/login?from=start
- group: start
  title: ''
  type: GettingStarted
  url: https://caybl.ai/guides
- group: auth
  href: https://artifacts.apis.io/caybl-ai/security/caybl-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caybl-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caybl.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://caybl.ai/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://caybl.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caybl.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caybl.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/caybl-ai/terms/caybl-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caybl-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caybl-ai/privacy/caybl-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caybl-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caybl-ai/eligibility/caybl-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caybl-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caybl-ai/ai-preferences/caybl-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caybl-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caybl-ai/data-license/caybl-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caybl-ai-data-license.yml
created: '2026-11-04'
description: Caybl.ai provides a hosted remote MCP server (https://api.caybl.ai/mcp, OAuth) that connects Google Analytics, Google Ads, Search Console, Bing Webmaster Tools, Microsoft Advertising, Reddit Ads, ChatGPT Ads, LinkedIn Ads, PageSpeed Insights, SEO data, Tag Manager and YouTube to AI assistants like Claude, ChatGPT, and Gemini, and publishes an MCP server card, an RFC 9727 API catalog, an AI catalog, llms.txt and Agent Skills. Users can ask natural‑language questions about their analytics data without needing tokens or exports, leveraging a simple login with Google. The service offers a free starter tier and paid plans for higher query volumes, targeting marketers and developers integrating analytics insights into AI workflows.
image: https://caybl.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.caybl.ai requiring OAuth; 206 tools listed.
  name: Caybl MCP server
  slug: caybl-mcp-server
modified: '2026-12-19'
name: Caybl.ai
nav: Providers
network: true
overview: 'Caybl.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Artificial Intelligence, Marketing, MCP, and Google.


  Caybl.ai''s developer surface includes authentication, support, engineering blog, signup flow, getting-started guide, documentation, pricing, and 19 more developer resources.'
plans:
- name: Caybl.ai Plans Pricing
  plan_count: 4
  slug: caybl-ai-plans-pricing
random_paper: 10
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 34.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.84
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.1
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Caybl.ai Authentication
  slug: caybl-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Caybl.ai Domain Security
  slug: caybl-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 18
skills:
- name: chatgpt-ads-weekly-review
  slug: caybl-ai-chatgpt-ads-weekly-review
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-chatgpt-ads-weekly-review.md
- name: core-web-vitals-audit
  slug: caybl-ai-core-web-vitals-audit
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-core-web-vitals-audit.md
- name: ga4-audit
  slug: caybl-ai-ga4-audit
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-ga4-audit.md
- name: google-ads-budget-pacing
  slug: caybl-ai-google-ads-budget-pacing
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-google-ads-budget-pacing.md
- name: google-ads-impression-share
  slug: caybl-ai-google-ads-impression-share
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-google-ads-impression-share.md
- name: google-ads-negative-keywords
  slug: caybl-ai-google-ads-negative-keywords
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-google-ads-negative-keywords.md
- name: google-ads-wasted-spend
  slug: caybl-ai-google-ads-wasted-spend
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-google-ads-wasted-spend.md
- name: google-ads-weekly-digest
  slug: caybl-ai-google-ads-weekly-digest
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-google-ads-weekly-digest.md
- name: gtm-tracking-audit
  slug: caybl-ai-gtm-tracking-audit
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-gtm-tracking-audit.md
- name: gtm-what-changed
  slug: caybl-ai-gtm-what-changed
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-gtm-what-changed.md
- name: microsoft-ads-wasted-spend
  slug: caybl-ai-microsoft-ads-wasted-spend
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-microsoft-ads-wasted-spend.md
- name: page-speed-regression-check
  slug: caybl-ai-page-speed-regression-check
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-page-speed-regression-check.md
- name: seo-audit-search-console
  slug: caybl-ai-seo-audit-search-console
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-seo-audit-search-console.md
- name: seo-rank-tracking
  slug: caybl-ai-seo-rank-tracking
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-seo-rank-tracking.md
- name: seo-vs-ads-overlap
  slug: caybl-ai-seo-vs-ads-overlap
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-seo-vs-ads-overlap.md
- name: youtube-channel-review
  slug: caybl-ai-youtube-channel-review
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-youtube-channel-review.md
- name: youtube-revenue-review
  slug: caybl-ai-youtube-revenue-review
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-youtube-revenue-review.md
- name: youtube-to-website
  slug: caybl-ai-youtube-to-website
  url: https://artifacts.apis.io/caybl-ai/skills/caybl-ai-youtube-to-website.md
slug: caybl-ai
tags:
- Analytics
- Artificial Intelligence
- Marketing
- MCP
- Google
website: https://caybl.ai/
---
