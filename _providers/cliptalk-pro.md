---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ''
  name: ClipTalk API v1
  slug: cliptalk-api-v1
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/cliptalk-pro/conventions/cliptalk-pro-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cliptalk-pro-conventions.yml
- group: design
  href: https://artifacts.apis.io/cliptalk-pro/conventions/cliptalk-pro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cliptalk-pro-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/payamsaremi/cliptalk-mcp/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/cliptalk-pro/authentication/cliptalk-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cliptalk-pro-authentication.yml
- group: design
  href: https://artifacts.apis.io/cliptalk-pro/errors/cliptalk-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cliptalk-pro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cliptalk-pro/conformance/cliptalk-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cliptalk-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cliptalk-pro/llms/cliptalk-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cliptalk-pro-llms.txt
- group: other
  href: https://artifacts.apis.io/cliptalk-pro/a2a/cliptalk-pro-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cliptalk-pro-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cliptalk-pro/mcp/cliptalk-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cliptalk-pro-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cliptalk-pro/well-known/cliptalk-pro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cliptalk-pro-security.txt
- group: auth
  href: https://artifacts.apis.io/cliptalk-pro/well-known/cliptalk-pro-cliptalk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cliptalk-pro-cliptalk-security.txt
- group: agent
  href: https://artifacts.apis.io/cliptalk-pro/well-known/cliptalk-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cliptalk-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/cliptalk-pro/hosts/cliptalk-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cliptalk-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/cliptalk-pro/vendors/cliptalk-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cliptalk-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cliptalk-pro/security/cliptalk-pro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cliptalk-pro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cliptalk-pro/security/cliptalk-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cliptalk-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cliptalk.pro
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cliptalk.pro/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://www.cliptalk.pro/api/v1
- group: docs
  title: ''
  type: APIReference
  url: https://www.cliptalk.pro/api/v1
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cliptalk.pro/api/v1
- group: operate
  title: ''
  type: Support
  url: https://www.cliptalk.pro/contact
- group: company
  title: ''
  type: Blog
  url: https://www.cliptalk.pro/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cliptalk.pro/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.cliptalk.pro/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cliptalk.pro/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cliptalk.pro/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cliptalk-pro/terms/cliptalk-pro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cliptalk-pro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cliptalk-pro/privacy/cliptalk-pro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cliptalk-pro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cliptalk-pro/eligibility/cliptalk-pro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cliptalk-pro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cliptalk-pro/ai-preferences/cliptalk-pro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cliptalk-pro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cliptalk-pro/data-license/cliptalk-pro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cliptalk-pro-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: API reference is provided as markdown at https://www.cliptalk.pro/api/v1 but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec is published.
  evidence:
  - status: 200
    url: https://www.cliptalk.pro/api/v1
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: ClipTalk provides an AI-powered video creation platform that instantly generates short-form videos for Instagram Reels, YouTube Shorts, TikTok, and other social media. Users describe a concept or provide media, and the service automatically scripts, selects visuals, adds voiceovers, captions, and music, delivering a ready-to-post MP4. The platform also offers a suite of AI tools for content creators, marketers, and developers via a REST API and MCP integration, enabling automated video production at scale.
image: https://www.cliptalk.pro/cliptalk-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.cliptalk.pro requiring OAuth.
  name: ClipTalk MCP Server
  slug: cliptalk-pro-mcp-yml
modified: '2026-10-29'
name: ClipTalk
nav: Providers
network: true
overview: 'ClipTalk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Social Media, and Automation.


  ClipTalk''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: ClipTalk Plans Pricing
  plan_count: 0
  slug: cliptalk-pro-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: ClipTalk Rate Limits
  slug: cliptalk-pro-rate-limits
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 33.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.2
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cliptalk-pro/cliptalk-pro-2026-11-03T124443.png
security:
- kind: authentication
  name: ClipTalk Authentication
  slug: cliptalk-pro-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ClipTalk Domain Security
  slug: cliptalk-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ClipTalk Vulnerability Disclosure
  slug: cliptalk-pro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cliptalk-pro
tags:
- Company
- Artificial Intelligence
- Video
- Social Media
- Automation
website: https://cliptalk.pro
---
