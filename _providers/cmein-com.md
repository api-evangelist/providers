---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) documented at cmein.com/mcp that lets AI assistants such as Claude, ChatGPT and Cursor use ten CMeIn tools. Six need no account (photo_advice, cmein_pricing, see_ex
  name: CMeIn MCP Server
  slug: cmein-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/cmein-com/plans/cmein-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cmein-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cmein-com/conventions/cmein-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cmein-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cmein-com/authentication/cmein-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cmein-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cmein-com/scopes/cmein-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cmein-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/cmein-com/conformance/cmein-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cmein-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cmein-com/llms/cmein-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cmein-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cmein-com/well-known/cmein-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cmein-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cmein-com/hosts/cmein-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cmein-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cmein-com/integrations/cmein-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cmein-com-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://cmein.com/blog/self-hosted-ai-image-generator
- group: auth
  href: https://artifacts.apis.io/cmein-com/security/cmein-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cmein-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cmein.com/
- group: docs
  title: Connect CMeIn to Your AI Assistant (MCP Server)
  type: Documentation
  url: https://cmein.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://cmein.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cmein.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://cmein.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://cmein.com/faq
- group: company
  title: ''
  type: About
  url: https://cmein.com/about
- group: company
  title: ''
  type: Careers
  url: https://cmein.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cmein.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cmein.com/privacy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/cmein.app/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@cmein-ai
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/app/id6777321629
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.cmein.ai
- group: commercial
  href: https://artifacts.apis.io/cmein-com/terms/cmein-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cmein-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cmein-com/privacy/cmein-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cmein-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cmein-com/eligibility/cmein-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cmein-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cmein-com/ai-preferences/cmein-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cmein-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cmein-com/data-license/cmein-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cmein-com-data-license.yml
created: '2026-11-04'
description: CMeIn (CMeIn AI) is a consumer AI photo service operated from the Tel Aviv District, Israel, that turns a handful of ordinary reference selfies into realistic AI-generated photos of the user for dating profiles, social media, profile pictures and professional headshots, deliberately without beautifying. It ships web, iOS and Android apps, a set of free image tools (background remover, resizer, format converters, dating profile review), and a documented remote MCP server at https://mcp.cmein.com/mcp that lets AI assistants such as Claude, ChatGPT and Cursor search its guides and films and, once an account is connected, check credits and past generations.
examples:
- key_count: 3
  name: CMeIn Mcp Tools List
  slug: cmein-com-mcp-tools-list
image: https://cmein.com/favicon-512.png?v=2
layout: provider
mcp_servers:
- description: ''
  name: CMeIn MCP Server
  slug: mcp
modified: '2026-11-04'
name: CMeIn
nav: Providers
network: true
overview: 'CMeIn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Image Generation, Photos, and Dating.


  CMeIn''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, support, YouTube channel, and 23 more developer resources.'
plans:
- name: CMeIn Plans Pricing
  plan_count: 3
  slug: cmein-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: CMeIn Rate Limits
  slug: cmein-com-rate-limits
scopes:
- name: CMeIn Scopes
  scope_count: 5
  slug: cmein-com-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    base: 30.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.42
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CMeIn Authentication
  slug: cmein-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CMeIn Domain Security
  slug: cmein-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cmein-com
tags:
- Company
- Artificial Intelligence
- AI Image Generation
- Photos
- Dating
- Headshots
- Consumer App
- MCP
website: https://cmein.com/
---
