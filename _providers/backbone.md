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
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://backbone.com/blogs/news
- group: company
  title: ''
  type: BlogRSS
  url: https://backbone.com/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://backbone.com/
- group: operate
  title: ''
  type: Support
  url: https://help.backbone.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://backbone.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://backbone.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/backbone/llms/backbone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backbone-llms.txt
- group: agent
  href: https://artifacts.apis.io/backbone/well-known/backbone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/backbone-well-known.yml
- group: agent
  href: https://artifacts.apis.io/backbone/mcp/backbone-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/backbone-mcp.yml
- group: auth
  href: https://artifacts.apis.io/backbone/authentication/backbone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/backbone-authentication.yml
- group: auth
  href: https://artifacts.apis.io/backbone/security/backbone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backbone-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/backbone/terms/backbone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/backbone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/backbone/privacy/backbone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backbone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/backbone/eligibility/backbone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/backbone-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/backbone/ai-preferences/backbone-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/backbone-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/backbone/data-license/backbone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/backbone-data-license.yml
created: '2026-07-17'
description: Backbone is a mobile gaming company that makes the Backbone One controller — a snap-on gamepad for iPhone and Android — and the Backbone app, a mobile gaming platform that unifies a player's game library across cloud gaming, console Remote Play, and streaming services with game discovery, capture, and social features. The company sells hardware and accessories through a Shopify-hosted storefront (backbone.com) that exposes an agent-commerce surface via the Universal Commerce Protocol (UCP) MCP endpoint and Shopify Customer Account OIDC. Backbone is a portfolio company of Index Ventures. This profile was enriched from Backbone's public web surface; the company publishes no first-party developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/backbone.png
layout: provider
mcp_servers:
- description: Remote MCP server at backbone.com over HTTP; 5 tools listed.
  name: Backbone MCP Server
  slug: backbone-ucp-shopping
modified: '2026-10-06'
name: Backbone
nav: Providers
network: true
overview: 'Backbone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Entertainment, Gaming, Mobile Gaming, and Gaming Controller.


  Backbone''s developer surface includes engineering blog, support, authentication, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/backbone/backbone-2026-08-07T162110.png
security:
- kind: authentication
  name: Backbone Authentication
  slug: backbone-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Backbone Domain Security
  slug: backbone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: backbone
tags:
- Company
- Entertainment
- Gaming
- Mobile Gaming
- Gaming Controller
- Consumer Electronics
- Hardware
- E-Commerce
website: https://backbone.com/
---
