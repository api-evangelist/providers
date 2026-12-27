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
    error_semantics: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server (Streamable HTTP) at https://aibanana2.com/mcp that lets Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf drive the AIBanana2.com virtual staging studio from chat. The server requires a
  name: AIBanana2.com Image MCP
  slug: aibanana2com-image-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aibanana2-com/plans/aibanana2-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aibanana2-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aibanana2-com/conventions/aibanana2-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aibanana2-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aibanana2-com/authentication/aibanana2-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aibanana2-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aibanana2-com/scopes/aibanana2-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aibanana2-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/aibanana2-com/lifecycle/aibanana2-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aibanana2-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aibanana2-com/errors/aibanana2-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aibanana2-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aibanana2-com/conformance/aibanana2-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aibanana2-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aibanana2-com/llms/aibanana2-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aibanana2-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aibanana2-com/well-known/aibanana2-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aibanana2-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aibanana2-com/hosts/aibanana2-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aibanana2-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/aibanana2-com/integrations/aibanana2-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aibanana2-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aibanana2-com/vendors/aibanana2-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aibanana2-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aibanana2-com/security/aibanana2-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aibanana2-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aibanana2.com
- group: docs
  title: ''
  type: Documentation
  url: https://aibanana2.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://aibanana2.com/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://aibanana2.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://aibanana2.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://aibanana2.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aibanana2.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aibanana2.com/privacy-policy
- group: other
  title: ''
  type: AcceptableUse
  url: https://aibanana2.com/acceptable-use
- group: other
  title: ''
  type: RefundPolicy
  url: https://aibanana2.com/refund-policy
created: '2026-12-24'
description: AIBanana2.com is a browser-based virtual staging studio for real estate listing photos. Users upload a JPG, PNG or WebP room photo and run Stage to furnish an empty room, Declutter to clear personal belongings, or Restyle to change the look while keeping the layout, picking a room type and one of twelve interior styles. Walls, windows, doors, floor and the view through windows are kept as photographed; a structure check compares edges before and after each render and offers a free re-render when they look moved. Downloads carry a "Virtually staged" label by default, removable only after the user ticks that they will disclose the staging in their listing. Rendering runs on Nano Banana 2.1 and Nano Banana Pro (Google Gemini image models); AIBanana2.com is independent and not affiliated with Google. An MCP server lets Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf drive the studio from chat using the user's own credits.
image: https://aibanana2.com/og.jpg
layout: provider
mcp_servers:
- description: ''
  name: AIBanana2.com MCP Server
  slug: mcp
modified: '2026-12-24'
name: AIBanana2.com
nav: Providers
network: true
overview: 'AIBanana2.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Virtual Staging, Real Estate, Interior Design, Listing Photos, and AI Image Generation.


  AIBanana2.com''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, and 17 more developer resources.'
plans:
- name: AIBanana2.com Plans Pricing
  plan_count: 8
  slug: aibanana2-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: AIBanana2.com Rate Limits
  slug: aibanana2-com-rate-limits
scopes:
- name: AIBanana2.com Scopes
  scope_count: 4
  slug: aibanana2-com-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 28.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.64
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AIBanana2.com Authentication
  slug: aibanana2-com-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: AIBanana2.com Domain Security
  slug: aibanana2-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aibanana2-com
tags:
- Virtual Staging
- Real Estate
- Interior Design
- Listing Photos
- AI Image Generation
- Photo Editing
- MCP
website: https://aibanana2.com
---
