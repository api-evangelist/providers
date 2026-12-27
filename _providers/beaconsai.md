---
access_model:
  confidence: high
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - plans
  - https://beacons.ai/i/pricing
  - https://account.beacons.ai/signup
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
- description: A live, first-party Model Context Protocol server exposing a Beacons creator's own data to an agent. Discovered through the RFC 9728 Protected Resource Metadata document Beacons serves at https://beac
  name: Beacons Creator MCP Server
  slug: beacons-creator-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/beaconsai/rate-limits/beaconsai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beaconsai-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/beaconsai/security/beaconsai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beaconsai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beacons.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://beacons.ai/i/pricing
- group: commercial
  href: https://artifacts.apis.io/beaconsai/plans/beaconsai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beaconsai-plans-pricing.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.beacons.ai/en
- group: operate
  title: ''
  type: Support
  url: https://help.beacons.ai/en
- group: company
  title: ''
  type: Blog
  url: https://beacons.ai/i/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beacons.ai/i/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beacons.ai/i/beacons-privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://account.beacons.ai/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BeaconsAI
- group: operate
  title: ''
  type: StatusPage
  url: https://status.beacons.ai
- group: design
  href: https://artifacts.apis.io/beaconsai/lifecycle/beaconsai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beaconsai-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://beacons.ai/i/whats-new
- group: operate
  href: https://artifacts.apis.io/beaconsai/changelog/beaconsai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beaconsai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/beaconsai/well-known/beaconsai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beaconsai-well-known.yml
- group: design
  href: https://artifacts.apis.io/beaconsai/conformance/beaconsai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beaconsai-conformance.yml
- group: other
  title: ''
  type: LinkInBio
  url: https://beacons.ai/i/app-pages/link-in-bio
- group: other
  title: ''
  type: Store
  url: https://beacons.ai/i/app-pages/store
- group: other
  title: ''
  type: EmailMarketing
  url: https://beacons.ai/i/app-pages/email-marketing
- group: other
  title: ''
  type: MediaKit
  url: https://beacons.ai/i/app-pages/media-kit
- group: agent
  href: https://artifacts.apis.io/beaconsai/llms/beaconsai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beaconsai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/beaconsai/terms/beaconsai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beaconsai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beaconsai/privacy/beaconsai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beaconsai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beaconsai/eligibility/beaconsai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beaconsai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beaconsai/ai-preferences/beaconsai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beaconsai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beaconsai/data-license/beaconsai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beaconsai-data-license.yml
created: '2026-07-17'
description: Beacons.ai is an all-in-one creator business platform for creators, talent managers, and brands. It combines link-in-bio pages, creator websites, media kits, digital storefronts, email marketing, affiliate monetization, analytics, and creator-brand collaboration tools into one integrated product. Beacons helps creators build an owned web presence, grow and own their audience, monetize through products, affiliate links, and sponsorships, and manage creator-business workflows from a single place, with dedicated tooling for talent managers and brands running creator partnerships. Beacons.ai was surfaced as a portfolio company of a16z and profiled in the API Evangelist network. Beacons publishes no developer portal, no API reference and no OpenAPI, but it does operate a live, OAuth-protected Model Context Protocol server for creator data at https://beacons.ai/api/v001/creator/mcp, discoverable only through the RFC 8414 and RFC 9728 documents it serves at /.well-known/ — an agent
  surface that exists without any human-facing documentation.
image: https://beacons.ai/_framerusercontent/assets/xYEVVu9ePuRZMJOTTdnZi0MEUEM.png
layout: provider
mcp_servers:
- description: Remote MCP server at beacons.ai over streamable HTTP requiring OAuth.
  name: Beacons Creator MCP
  slug: beacons-creator-mcp
modified: '2026-08-13'
name: Beacons.ai
nav: Providers
network: true
overview: 'Beacons.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, Link-in-bio, Creator Website Builder, and Creator Storefront.


  Beacons.ai''s developer surface includes pricing, support, engineering blog, signup flow, changelog, and 23 more developer resources.'
plans:
- name: Beacons.ai Plans Pricing
  plan_count: 4
  slug: beaconsai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Beacons.ai Rate Limits
  slug: beaconsai-rate-limits
scopes:
- name: Beacons.ai Scopes
  scope_count: 1
  slug: beaconsai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 33.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.32
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 35.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beaconsai/beaconsai-2026-07-25T202526.png
security:
- kind: authentication
  name: Beacons.ai Authentication
  slug: beaconsai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Beacons.ai Domain Security
  slug: beaconsai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beaconsai
tags:
- Company
- Creator Economy
- Link-in-bio
- Creator Website Builder
- Creator Storefront
- Media Kit
- Email Marketing
- Affiliate Marketing
- Creator Monetization
- Influencer Software
- MCP
- Agent-Native
website: https://beacons.ai
---
