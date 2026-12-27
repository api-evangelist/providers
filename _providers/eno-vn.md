---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: eno.vn Agentic Access
  operation_count: 32
  slug: eno-vn-agentic-access
  summary_line: 32 operations · 17 acting
api_count: 1
apis:
- baseURL: https://eno.vn/api/v1
  baseurl_source: declared
  description: The Ads API from eno.vn, for ads.
  name: eno.vn Ads API
  slug: eno-vn-ads-api
- baseURL: https://eno.vn/api/v1
  baseurl_source: declared
  description: The Analytics API from eno.vn, for analytics.
  name: eno.vn Analytics API
  slug: eno-vn-analytics-api
- baseURL: https://eno.vn/api/v1
  baseurl_source: declared
  description: The Listings API from eno.vn, for listings.
  name: eno.vn Listings API
  slug: eno-vn-listings-api
- baseURL: https://eno.vn/api/v1
  baseurl_source: declared
  description: The Media API from eno.vn, for media.
  name: eno.vn Media API
  slug: eno-vn-media-api
- baseURL: https://eno.vn/api/v1
  baseurl_source: declared
  description: The Oauth API from eno.vn, for oauth.
  name: eno.vn OAuth API
  slug: eno-vn-oauth-api
- baseURL: https://eno.vn/api/v1
  baseurl_source: declared
  description: The Sandbox API from eno.vn, for sandbox.
  name: eno.vn Sandbox API
  slug: eno-vn-sandbox-api
- baseURL: https://eno.vn/api/v1
  baseurl_source: declared
  description: The Shop API from eno.vn, for shop.
  name: eno.vn Shop API
  slug: eno-vn-shop-api
- baseURL: https://eno.vn/api/v1
  baseurl_source: declared
  description: The Status API from eno.vn, for status.
  name: eno.vn Status API
  slug: eno-vn-status-api
- baseURL: https://eno.vn/api/v1
  baseurl_source: declared
  description: The Webhooks API from eno.vn, for webhooks.
  name: eno.vn Webhooks API
  slug: eno-vn-webhooks-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/eno-vn/agentic-access/eno-vn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eno-vn-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/eno-vn/plans/eno-vn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eno-vn-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eno-vn/rules/eno-vn-rules.yml
  title: ''
  type: Spectral
  url: rules/eno-vn-rules.yml
- group: design
  href: https://artifacts.apis.io/eno-vn/json-ld/eno-vn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eno-vn-context.jsonld
- group: design
  href: https://artifacts.apis.io/eno-vn/vocabulary/eno-vn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eno-vn-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eno-vn/data-model/eno-vn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eno-vn-data-model.yml
- group: build
  href: https://artifacts.apis.io/eno-vn/cli/eno-vn-cli.yml
  title: ''
  type: CLI
  url: cli/eno-vn-cli.yml
- group: design
  href: https://artifacts.apis.io/eno-vn/conventions/eno-vn-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eno-vn-conventions.yml
- group: design
  href: https://artifacts.apis.io/eno-vn/conventions/eno-vn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eno-vn-conventions.yml
- group: auth
  href: https://artifacts.apis.io/eno-vn/security/eno-vn-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/eno-vn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eno-vn/authentication/eno-vn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eno-vn-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://eno.vn/developers/versioning
- group: design
  href: https://artifacts.apis.io/eno-vn/lifecycle/eno-vn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eno-vn-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eno-vn/errors/eno-vn-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eno-vn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eno-vn/conformance/eno-vn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eno-vn-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eno-vn/llms/eno-vn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eno-vn-llms.txt
- group: other
  href: https://artifacts.apis.io/eno-vn/a2a/eno-vn-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/eno-vn-a2a.yml
- group: auth
  href: https://artifacts.apis.io/eno-vn/well-known/eno-vn-ws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eno-vn-ws-security.txt
- group: auth
  href: https://artifacts.apis.io/eno-vn/well-known/eno-vn-webservices-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eno-vn-webservices-security.txt
- group: auth
  href: https://artifacts.apis.io/eno-vn/well-known/eno-vn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eno-vn-security.txt
- group: auth
  href: https://artifacts.apis.io/eno-vn/well-known/eno-vn-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eno-vn-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/eno-vn/well-known/eno-vn-devportal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eno-vn-devportal-security.txt
- group: auth
  href: https://artifacts.apis.io/eno-vn/well-known/eno-vn-apidocs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eno-vn-apidocs-security.txt
- group: auth
  href: https://artifacts.apis.io/eno-vn/well-known/eno-vn-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eno-vn-api-security.txt
- group: auth
  href: https://artifacts.apis.io/eno-vn/well-known/eno-vn-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eno-vn-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/eno-vn/well-known/eno-vn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eno-vn-well-known.yml
- group: other
  href: https://artifacts.apis.io/eno-vn/hosts/eno-vn-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eno-vn-hosts.yml
- group: other
  href: https://artifacts.apis.io/eno-vn/vendors/eno-vn-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eno-vn-vendors.yml
- group: build
  href: https://artifacts.apis.io/eno-vn/packages/eno-vn-packages.yml
  title: ''
  type: SDKs
  url: packages/eno-vn-packages.yml
- group: build
  href: https://artifacts.apis.io/eno-vn/packages/eno-vn-packages.yml
  title: ''
  type: Packages
  url: packages/eno-vn-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://eno.vn/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eno.vn/terms
- group: operate
  title: ''
  type: Support
  url: https://eno.vn/help
- group: start
  title: ''
  type: Sandbox
  url: https://eno.vn/api/v1/sandbox/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eno.vn/privacy
- group: start
  title: ''
  type: Login
  url: https://eno.vn/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eno-vn
- group: auth
  href: https://artifacts.apis.io/eno-vn/scopes/eno-vn-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eno-vn-scopes.yml
- group: auth
  href: https://artifacts.apis.io/eno-vn/security/eno-vn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eno-vn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eno-vn/security/eno-vn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eno-vn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eno.vn/developers
- group: docs
  title: ''
  type: Documentation
  url: https://eno.vn/developers
created: '2026-12-19'
description: Eno.vn is a free classifieds marketplace serving expats, internationals, and locals in Vietnam. It enables users to buy, sell, rent, and connect across categories such as housing, jobs, furniture, electronics, and services, facilitating seamless transactions and community engagement within the Vietnamese market.
image: https://eno.vn/og/share-card.jpg
json_schemas:
- name: AdCreativeInput
  property_count: 8
  slug: eno-vn-ad-creative-input
- name: AdFigures
  property_count: 9
  slug: eno-vn-ad-figures
- name: ApiStatus
  property_count: 7
  slug: eno-vn-api-status
- name: ListingInput
  property_count: 21
  slug: eno-vn-listing-input
- name: ListingPatch
  property_count: 24
  slug: eno-vn-listing-patch
- name: Listing
  property_count: 45
  slug: eno-vn-listing
jsonld:
- class_count: 28
  name: Eno Vn Context
  property_count: 146
  slug: eno-vn-context
layout: provider
modified: '2026-12-19'
name: eno.vn
nav: Providers
network: true
overview: 'eno.vn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Ads API, Analytics API, Listings API, and 6 more. Tagged areas include Company, Marketplace, Classifieds, Vietnam, and Expat.


  The eno.vn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  eno.vn''s developer surface includes CLI, authentication, support, sandbox, documentation, and 37 more developer resources.'
plans:
- name: eno.vn Plans Pricing
  plan_count: 3
  slug: eno-vn-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: eno.vn API Rules
  rule_count: 67
  severity_counts:
    error: 50
    hint: 0
    info: 6
    warn: 11
  slug: eno-vn-rules
scopes:
- name: eno.vn Scopes
  scope_count: 5
  slug: eno-vn-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 54.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.29
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: eno.vn Authentication
  slug: eno-vn-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: eno.vn Domain Security
  slug: eno-vn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: eno.vn Vulnerability Disclosure
  slug: eno-vn-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eno-vn
tags:
- Company
- Marketplace
- Classifieds
- Vietnam
- Expat
website: https://eno.vn/developers
---
