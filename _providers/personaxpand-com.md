---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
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
- description: Remote MCP connector that lets Claude, ChatGPT and other assistants post, schedule, answer the inbox, change auto-reply rules and check analytics on a PersonaXpand account. OAuth sign-in with a Read o
  name: PersonaXpand MCP Server
  slug: personaxpand-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/personaxpand-com/plans/personaxpand-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/personaxpand-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/personaxpand-com/authentication/personaxpand-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/personaxpand-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/personaxpand-com/scopes/personaxpand-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/personaxpand-com-scopes.yml
- group: agent
  href: https://artifacts.apis.io/personaxpand-com/llms/personaxpand-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/personaxpand-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/personaxpand-com/well-known/personaxpand-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/personaxpand-com-security.txt
- group: agent
  href: https://artifacts.apis.io/personaxpand-com/well-known/personaxpand-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/personaxpand-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/personaxpand-com/hosts/personaxpand-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/personaxpand-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/personaxpand-com/vendors/personaxpand-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/personaxpand-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://personaxpand.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://personaxpand.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://personaxpand.com/blog/instagram-quick-replies
- group: company
  title: ''
  type: Website
  url: https://personaxpand.com
- group: docs
  title: ''
  type: Documentation
  url: https://personaxpand.com/features/ai-assistants
- group: auth
  href: https://artifacts.apis.io/personaxpand-com/security/personaxpand-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/personaxpand-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/personaxpand-com/security/personaxpand-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/personaxpand-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/personaxpand-com/security/personaxpand-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/personaxpand-com-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://personaxpand.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://personaxpand.com/blog
- group: operate
  title: ''
  type: Support
  url: https://personaxpand.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://personaxpand.com/account/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://personaxpand.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://personaxpand.com/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://personaxpand.com/llms.txt
created: '2026-12-16'
description: 'PersonaXpand (PersonaXpand by Nextoria Information Technology LLC, Dubai, United Arab Emirates) is a social media management app for creators, founders, small businesses and brands: it posts to Instagram, Facebook, X, LinkedIn, YouTube, Threads, TikTok and Bluesky, replies to comments, DMs and mentions in the user''s own voice with approval, and reports cross-platform analytics. It exposes a remote MCP server at https://personaxpand.com/mcp, secured with OAuth (read only or read and act scopes), listed in Claude''s connector directory and as a ChatGPT plugin, and publishes an llms.txt index.'
image: https://personaxpand.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at personaxpand.com requiring OAuth.
  name: PersonaXpand MCP Server
  slug: personaxpand-mcp-server
modified: '2026-12-16'
name: PersonaXpand
nav: Providers
network: true
overview: 'PersonaXpand is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing and Advertising, Social Media, Social Media Management, and MCP.


  PersonaXpand''s developer surface includes authentication, changelog, getting-started guide, documentation, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: PersonaXpand Plans Pricing
  plan_count: 4
  slug: personaxpand-com-plans-pricing
random_paper: 23
scopes:
- name: PersonaXpand Scopes
  scope_count: 2
  slug: personaxpand-com-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 17.9
      score: 42.1
      weight: 0.15
    base: 33.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PersonaXpand Authentication
  slug: personaxpand-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PersonaXpand Domain Security
  slug: personaxpand-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PersonaXpand Vulnerability Disclosure
  slug: personaxpand-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PersonaXpand Trust Center
  slug: personaxpand-com-trust-center
  summary_line: trust center published
slug: personaxpand-com
tags:
- Company
- Marketing and Advertising
- Social Media
- Social Media Management
- MCP
- AI Assistant
- Analytics
website: https://personaxpand.com
---
