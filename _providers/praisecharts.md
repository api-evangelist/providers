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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: PraiseCharts Agentic Access
  operation_count: 8
  slug: praisecharts-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 2
apis:
- baseURL: https://www.praisecharts.com/api/v1.0
  baseurl_source: declared
  description: The Catalog API from PraiseCharts — 1 operation(s) for catalog.
  name: PraiseCharts Catalog API
  slug: praisecharts-catalog-api
- baseURL: https://www.praisecharts.com/api/v1.0
  baseurl_source: declared
  description: The Download API from PraiseCharts — 1 operation(s) for download.
  name: PraiseCharts Download API
  slug: praisecharts-download-api
- baseURL: https://www.praisecharts.com/api/v1.0
  baseurl_source: declared
  description: The Library API from PraiseCharts — 2 operation(s) for library.
  name: PraiseCharts Library API
  slug: praisecharts-library-api
- baseURL: https://www.praisecharts.com/api/v1.0
  baseurl_source: declared
  description: The OAuth API from PraiseCharts — 3 operation(s) for oauth.
  name: PraiseCharts OAuth API
  slug: praisecharts-oauth-api
- baseURL: https://www.praisecharts.com/api/v1.0
  baseurl_source: declared
  description: The User API from PraiseCharts — 1 operation(s) for user.
  name: PraiseCharts User API
  slug: praisecharts-user-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/praisecharts/vendors/praisecharts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/praisecharts-vendors.yml
- group: agent
  href: https://artifacts.apis.io/praisecharts/agentic-access/praisecharts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/praisecharts-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/praisecharts/rules/praisecharts-rules.yml
  title: ''
  type: Spectral
  url: rules/praisecharts-rules.yml
- group: design
  href: https://artifacts.apis.io/praisecharts/vocabulary/praisecharts-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/praisecharts-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/praisecharts/security/praisecharts-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/praisecharts-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/praisecharts/errors/praisecharts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/praisecharts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/praisecharts/conformance/praisecharts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/praisecharts-conformance.yml
- group: agent
  href: https://artifacts.apis.io/praisecharts/well-known/praisecharts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/praisecharts-well-known.yml
- group: other
  href: https://artifacts.apis.io/praisecharts/hosts/praisecharts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/praisecharts-hosts.yml
- group: build
  href: https://artifacts.apis.io/praisecharts/packages/praisecharts-packages.yml
  title: ''
  type: SDKs
  url: packages/praisecharts-packages.yml
- group: build
  href: https://artifacts.apis.io/praisecharts/packages/praisecharts-packages.yml
  title: ''
  type: Packages
  url: packages/praisecharts-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.praisecharts.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.praisecharts.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.praisecharts.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PraiseCharts
- group: auth
  href: https://artifacts.apis.io/praisecharts/authentication/praisecharts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/praisecharts-authentication.yml
- group: auth
  href: https://artifacts.apis.io/praisecharts/security/praisecharts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/praisecharts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/praisecharts/security/praisecharts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praisecharts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.praisecharts.com/
- group: company
  title: ''
  type: Blog
  url: https://www.praisecharts.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.praisecharts.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.praisecharts.com/company/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.praisecharts.com/company/privacy
created: '2026-11-16'
description: PraiseCharts provides Christian sheet music for worshiping churches, offering a wide range of products such as chord charts, lead sheets, orchestrations, instrument packs, and multi‑tracks. Users can browse, purchase, and download music for various occasions including Christmas, Thanksgiving, and choral performances. The platform also features a blog, pricing information, and a library of top trending worship songs, serving musicians and worship leaders worldwide.
image: https://cdn-assets.praisecharts.com/content/emails/pc5_email_gold_header.png
layout: provider
modified: '2026-11-16'
name: PraiseCharts
nav: Providers
network: true
overview: 'PraiseCharts publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Download API, Library API, and 2 more. Tagged areas include Music, Christian, Worship, Sheet Music, and E-Commerce.


  The PraiseCharts catalog on APIs.io includes 1 Spectral governance ruleset.


  PraiseCharts'' developer surface includes support, documentation, authentication, engineering blog, pricing, and 18 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: PraiseCharts API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: praisecharts-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 51.5
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PraiseCharts Authentication
  slug: praisecharts-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PraiseCharts Domain Security
  slug: praisecharts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PraiseCharts Vulnerability Disclosure
  slug: praisecharts-vulnerability-disclosure
  summary_line: no policy recorded
slug: praisecharts
tags:
- Music
- Christian
- Worship
- Sheet Music
- E-Commerce
website: https://www.praisecharts.com/
---
