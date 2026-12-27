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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Nextdoor Agentic Access
  operation_count: 22
  slug: nextdoor-agentic-access
  summary_line: 22 operations · 13 acting
api_count: 1
apis:
- description: Nextdoor developer platform with Advertising, Sharing, and Content Display APIs for connecting with hyperlocal audiences.
  name: Nextdoor
  slug: nextdoor
- baseURL: https://developer.nextdoor.com
  baseurl_source: spec
  description: The Advertising API from Nextdoor — 7 operation(s) for advertising.
  name: Nextdoor Advertising API
  slug: nextdoor-advertising-api
- baseURL: https://developer.nextdoor.com
  baseurl_source: spec
  description: The Conversions API from Nextdoor — 1 operation(s) for conversions.
  name: Nextdoor Conversions API
  slug: nextdoor-conversions-api
- baseURL: https://developer.nextdoor.com
  baseurl_source: spec
  description: The Creatives API from Nextdoor — 4 operation(s) for creatives.
  name: Nextdoor Creatives API
  slug: nextdoor-creatives-api
- baseURL: https://developer.nextdoor.com
  baseurl_source: spec
  description: The Posts API from Nextdoor — 6 operation(s) for posts.
  name: Nextdoor Posts API
  slug: nextdoor-posts-api
- baseURL: https://developer.nextdoor.com
  baseurl_source: spec
  description: The Search API from Nextdoor — 4 operation(s) for search.
  name: Nextdoor Search API
  slug: nextdoor-search-api
artifact_total: 22
collections:
- collection_type: open
  name: Nextdoor Developer Advertising API
  slug: open-nextdoor-advertising-api
- collection_type: open
  name: Nextdoor Developer Advertising Conversions API
  slug: open-nextdoor-conversions-api
- collection_type: open
  name: Nextdoor Developer Advertising Creatives API
  slug: open-nextdoor-creatives-api
- collection_type: open
  name: Nextdoor Developer Advertising Posts API
  slug: open-nextdoor-posts-api
- collection_type: open
  name: Nextdoor Developer Advertising Search API
  slug: open-nextdoor-search-api
- collection_type: open
  name: Nextdoor Developer API
  slug: open-nextdoor
common:
- group: commercial
  href: https://artifacts.apis.io/nextdoor/plans/nextdoor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nextdoor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nextdoor/rate-limits/nextdoor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nextdoor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nextdoor/finops/nextdoor-finops.yml
  title: ''
  type: FinOps
  url: finops/nextdoor-finops.yml
- group: other
  href: https://artifacts.apis.io/nextdoor/capabilities/nextdoor-capability-edges.yml
  title: Nextdoor Business Capability Map
  type: CapabilityMap
  url: capabilities/nextdoor-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextdoor.com/
- group: agent
  href: https://artifacts.apis.io/nextdoor/agentic-access/nextdoor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nextdoor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nextdoor/security/nextdoor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nextdoor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nextdoor/security/nextdoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextdoor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nextdoor/authentication/nextdoor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nextdoor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nextdoor/scopes/nextdoor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nextdoor-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nextdoor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nextdoor-com
- group: docs
  title: Nextdoor Developer Documentation
  type: Documentation
  url: https://developer.nextdoor.com/docs
- group: docs
  title: Nextdoor API Reference
  type: Reference
  url: https://developer.nextdoor.com/reference
- group: operate
  title: Nextdoor Changelog
  type: ChangeLog
  url: https://developer.nextdoor.com/changelog
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.nextdoor.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.nextdoor.com/rss.xml
created: '2025-02-09'
description: Nextdoor for Developers offers APIs to advertise on, share to, and display content from Nextdoor, the neighborhood-based social network. The developer platform groups capabilities into Advertising APIs (campaign management and measurement), Sharing APIs (Share Plugin and Publish to Nextdoor), and Displaying Content APIs (Trending Posts, Search, and Public Agency Feed).
finops:
- has_sources: false
  method: generated
  name: Nextdoor Finops
  primary_unit: request
  service_category: API
  slug: nextdoor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nextdoor.png
layout: provider
mcp_servers:
- description: Remote MCP server at nextdoor.com over HTTP.
  name: Nextdoor MCP Server
  slug: nextdoor
modified: '2026-04-28'
name: Nextdoor
nav: Providers
network: true
overview: 'Nextdoor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Advertising API, Conversions API, Creatives API, and 3 more. Tagged areas include Social, Local, Advertising, Community, and Sharing.


  The Nextdoor catalog on APIs.io includes 1 Spectral governance ruleset.


  Nextdoor''s developer surface includes authentication, documentation, changelog, engineering blog, and 13 more developer resources.'
plans:
- name: Nextdoor Plans Pricing
  plan_count: 3
  slug: nextdoor-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Nextdoor Rate Limits
  slug: nextdoor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Nextdoor API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: nextdoor-rules
scopes:
- name: Nextdoor Scopes
  scope_count: 11
  slug: nextdoor-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.34
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 28.6
  previous_composite: 31.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nextdoor/nextdoor-2026-06-20T190257.png
security:
- kind: authentication
  name: Nextdoor Authentication
  slug: nextdoor-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Nextdoor Domain Security
  slug: nextdoor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nextdoor Vulnerability Disclosure
  slug: nextdoor-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: nextdoor
tags:
- Social
- Local
- Advertising
- Community
- Sharing
website: https://www.nextdoor.com/
---
