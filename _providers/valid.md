---
access_model:
  confidence: medium
  label: Customer Gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://valid.co/media-buying
  - https://mcp.valid.co/.well-known/oauth-protected-resource
  trial: false
  try_now: false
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
    mcp_server: verified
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A live first-party Model Context Protocol server that lets a Valid managed-service client query their whole advertising account — spend, channels, creative performance, attribution — in plain English '
  name: Valid Chat With Your Ads MCP Server
  slug: valid-chat-with-your-ads-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/valid/mcp/valid-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/valid-hosted-mcp.yml
- group: operate
  href: https://artifacts.apis.io/valid/rate-limits/valid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/valid-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/valid/security/valid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valid.co
- group: start
  title: ''
  type: Login
  url: https://clients.valid.co
- group: other
  title: ''
  type: CaseStudies
  url: https://valid.co/case-studies
- group: company
  title: ''
  type: Careers
  url: https://valid.co/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valid.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valid.co/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: mailto:hello@valid.co
- group: operate
  title: ''
  type: Support
  url: mailto:support@valid.co
- group: agent
  href: https://artifacts.apis.io/valid/well-known/valid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valid-well-known.yml
- group: agent
  href: https://artifacts.apis.io/valid/llms/valid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valid-llms.txt
- group: design
  href: https://artifacts.apis.io/valid/conformance/valid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valid-conformance.yml
- group: design
  href: https://artifacts.apis.io/valid/lifecycle/valid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/valid-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/valid/plans/valid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/valid-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/valid/terms/valid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/valid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/valid/privacy/valid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valid/eligibility/valid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/valid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/valid/ai-preferences/valid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/valid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/valid/data-license/valid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/valid-data-license.yml
created: '2026-07-17'
description: 'Valid is an AI-native advertising agency that grows consumer companies through an end-to-end performance marketing offering, combining AI-generated performance creative (20+ ads per month, moving from concept to launch in about three days), brand-specific AI-influencers with organic followings, and managed media buying across Meta, TikTok, Google, Snap, and AppLovin. Every managed client also receives the "Chat With Your Ads" MCP server — a live, first-party Model Context Protocol endpoint at mcp.valid.co that lets an agent query the whole ad account in plain English. That MCP surface is customer-gated rather than public: it is protected by an OAuth 2.1 authorization code flow with PKCE and RFC 7591 dynamic client registration, and it correctly serves the full RFC 9728 / RFC 8414 discovery chain, but Valid publishes no developer portal, no documentation, no OpenAPI, and no tool catalog, so the capability surface is invisible without a client account. Valid is backed by Canaan
  Partners and based in San Francisco, California.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/valid.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.valid.co over HTTP.
  name: Chat With Your Ads MCP Server
  slug: chat-with-your-ads-mcp-server
modified: '2026-08-12'
name: Valid
nav: Providers
network: true
overview: 'Valid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Marketing, Artificial Intelligence, and Creative.


  Valid''s developer surface includes support and 20 more developer resources.'
plans:
- name: Valid Plans Pricing
  plan_count: 0
  slug: valid-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Valid Rate Limits
  slug: valid-rate-limits
scopes:
- name: Valid Scopes
  scope_count: 3
  slug: valid-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 21.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.26
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valid/valid-2026-09-02T165318.png
security:
- kind: authentication
  name: Valid Authentication
  slug: valid-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Valid Domain Security
  slug: valid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: valid
tags:
- Company
- Advertising
- Marketing
- Artificial Intelligence
- Creative
- Media Buying
- Influencers
- MCP
- Agents
- Performance Marketing
website: https://valid.co
---
