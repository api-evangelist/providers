---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (serverInfo name communitymentions, version 1.0.0) advertised as the official access point in communitymentions.com/llms.txt. It tracks which Reddit communities AI answers cite and e
  name: CommunityMentions MCP Server
  slug: communitymentions-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/communitymentions-com/plans/communitymentions-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/communitymentions-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/communitymentions-com/conventions/communitymentions-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/communitymentions-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/communitymentions-com/authentication/communitymentions-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/communitymentions-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/communitymentions-com/llms/communitymentions-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/communitymentions-com-llms.txt
- group: other
  href: https://artifacts.apis.io/communitymentions-com/hosts/communitymentions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/communitymentions-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/communitymentions-com/vendors/communitymentions-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/communitymentions-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/communitymentions-com/security/communitymentions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/communitymentions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://communitymentions.com/
- group: company
  title: ''
  type: About
  url: https://communitymentions.com/company
- group: company
  title: ''
  type: Blog
  url: https://communitymentions.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://communitymentions.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://communitymentions.com/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://communitymentions.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/communitymentions-com
- group: operate
  title: ''
  type: Support
  url: mailto:ryan@communitymentions.com
- group: other
  href: https://artifacts.apis.io/communitymentions-com/privacy/communitymentions-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/communitymentions-com-privacy-policy.yml
created: '2026-11-04'
description: CommunityMentions (CommunityMentions.com) is a Reddit marketing service founded by Ryan Doyle in September 2025. It finds threads where buyers ask for recommendations and posts daily comments naming a client's brand on Reddit, YouTube, Medium, LinkedIn and X, so the brand shows up in AI search answers and Google. AI drafts the comments, clients approve the voice in Slack, people with established accounts post them, and a daily Slack report links each verified comment. The site lists the service at $1,000 a month, month-to-month, after a $1 setup charge, and offers a free sample. It also exposes an MCP endpoint at communitymentions.com/api/mcp.
image: https://communitymentions.com/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: CommunityMentions MCP Server
  slug: mcp
modified: '2026-11-04'
name: CommunityMentions
nav: Providers
network: true
overview: 'CommunityMentions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reddit Marketing, Brand Mentions, Social Media Marketing, and AI Search Visibility.


  CommunityMentions'' developer surface includes authentication, engineering blog, pricing, support, and 12 more developer resources.'
plans:
- name: CommunityMentions Plans Pricing
  plan_count: 3
  slug: communitymentions-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: CommunityMentions Rate Limits
  slug: communitymentions-com-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.37
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CommunityMentions Authentication
  slug: communitymentions-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CommunityMentions Domain Security
  slug: communitymentions-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: communitymentions-com
tags:
- Company
- Reddit Marketing
- Brand Mentions
- Social Media Marketing
- AI Search Visibility
- Community Marketing
- SEO
- MCP
website: https://communitymentions.com/
---
