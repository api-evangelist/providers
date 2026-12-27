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
    agent_skills: false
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-driven commerce surface served natively on the Shopify-powered Urtopia storefront: UCP discovery at /.well-known/ucp, MCP tools for catalog search, product details, cart management, policies/FAQ'
  name: Urtopia Storefront Agent Commerce (UCP / MCP)
  slug: urtopia-storefront-agent-commerce-ucp-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://newurtopia.com/blogs/blog.atom
- group: auth
  href: https://artifacts.apis.io/urtopia/security/urtopia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urtopia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newurtopia.com/
- group: operate
  title: ''
  type: Support
  url: https://newurtopia.com/pages/contactus
- group: company
  title: ''
  type: Blog
  url: https://newurtopia.com/blogs/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newurtopia.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newurtopia.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/urtopia/mcp/urtopia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/urtopia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/urtopia/llms/urtopia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urtopia-llms.txt
- group: agent
  href: https://artifacts.apis.io/urtopia/well-known/urtopia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/urtopia-well-known.yml
- group: auth
  href: https://artifacts.apis.io/urtopia/authentication/urtopia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/urtopia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/urtopia/scopes/urtopia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/urtopia-scopes.yml
- group: design
  href: https://artifacts.apis.io/urtopia/conformance/urtopia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urtopia-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/urtopia/terms/urtopia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/urtopia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/urtopia/privacy/urtopia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/urtopia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/urtopia/eligibility/urtopia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/urtopia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/urtopia/ai-preferences/urtopia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/urtopia-ai-preferences.yml
created: '2026-07-17'
description: 'Urtopia designs and sells smart carbon-fiber electric bikes, pairing lightweight frames and premium components with a connected riding experience through the companion Urtopia App. The company is backed by DCM Ventures and sells direct through its Shopify-powered storefront at newurtopia.com (with regional stores for Europe and Australia and a B2B dealer portal), where the store exposes an agent-ready commerce surface: a published llms.txt with agent instructions, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and live MCP endpoints for catalog search, cart, and buyer-approved checkout.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/urtopia.png
layout: provider
mcp_servers:
- description: Remote MCP server at newurtopia.com over HTTP; 5 tools listed.
  name: Urtopia MCP Server
  slug: urtopia-storefront
modified: '2026-10-06'
name: Urtopia
nav: Providers
network: true
overview: 'Urtopia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Bikes, Electric Vehicles, and Cycling.


  Urtopia''s developer surface includes support, engineering blog, authentication, and 14 more developer resources.'
random_paper: 12
scopes:
- name: Urtopia Scopes
  scope_count: 4
  slug: urtopia-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.32
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 23.3
  provenance:
    conformance: first-party
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/urtopia/urtopia-2026-09-02T165222.png
security:
- kind: authentication
  name: Urtopia Authentication
  slug: urtopia-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Urtopia Domain Security
  slug: urtopia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urtopia
tags:
- Company
- Consumer
- E-Bikes
- Electric Vehicles
- Cycling
- Smart Hardware
- Mobility
- E-Commerce
website: https://newurtopia.com/
---
