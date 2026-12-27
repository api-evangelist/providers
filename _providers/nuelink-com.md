---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.nuelink.com
  baseurl_source: declared
  description: 'Nuelink API as documented publicly: 39 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nuelink API
  slug: nuelink-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/nuelink-com/capabilities/nuelink-com-capability-edges.yml
  title: Nuelink Business Capability Map
  type: CapabilityMap
  url: capabilities/nuelink-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/nuelink-com/well-known/nuelink-com-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nuelink-com-blog-security.txt
- group: operate
  href: https://artifacts.apis.io/nuelink-com/rate-limits/nuelink-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuelink-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nuelink-com/plans/nuelink-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuelink-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nuelink-com/rules/nuelink-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nuelink-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nuelink-com/json-ld/nuelink-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nuelink-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nuelink-com/vocabulary/nuelink-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nuelink-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nuelink-com/data-model/nuelink-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nuelink-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/nuelink-com/cli/nuelink-com-cli.yml
  title: ''
  type: CLI
  url: cli/nuelink-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/nuelink-com/changelog/nuelink-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nuelink-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/nuelink-com/conventions/nuelink-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nuelink-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nuelink-com/security/nuelink-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nuelink-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nuelink-com/authentication/nuelink-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuelink-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/nuelink-com/lifecycle/nuelink-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nuelink-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nuelink-com/lifecycle/nuelink-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nuelink-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nuelink-com/conformance/nuelink-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuelink-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nuelink-com/llms/nuelink-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuelink-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/nuelink-com/well-known/nuelink-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nuelink-com-security.txt
- group: auth
  href: https://artifacts.apis.io/nuelink-com/well-known/nuelink-com-public-pages-astro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nuelink-com-public-pages-astro-security.txt
- group: auth
  href: https://artifacts.apis.io/nuelink-com/well-known/nuelink-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nuelink-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/nuelink-com/well-known/nuelink-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nuelink-com-help-security.txt
- group: auth
  href: https://artifacts.apis.io/nuelink-com/well-known/nuelink-com-feedback-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nuelink-com-feedback-security.txt
- group: auth
  href: https://artifacts.apis.io/nuelink-com/well-known/nuelink-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nuelink-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/nuelink-com/well-known/nuelink-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nuelink-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/nuelink-com/well-known/nuelink-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nuelink-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nuelink-com/hosts/nuelink-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuelink-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuelink-com/vendors/nuelink-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuelink-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/nuelink-com/packages/nuelink-com-packages.yml
  title: ''
  type: SDKs
  url: packages/nuelink-com-packages.yml
- group: build
  href: https://artifacts.apis.io/nuelink-com/packages/nuelink-com-packages.yml
  title: ''
  type: Packages
  url: packages/nuelink-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuelink.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.nuelink.com/
- group: start
  href: https://app.nuelink.com/signup?coupon=BFCM26
  title: ''
  type: SignUp
  url: https://app.nuelink.com/signup?coupon=BFCM26&utm_source=nuelink&utm_medium=website&utm_content=btn-nav
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuelink.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nuelink.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.nuelink.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nuelink.com/guides/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.nuelink.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nuelink.com/guides/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nuelink
- group: auth
  href: https://artifacts.apis.io/nuelink-com/security/nuelink-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nuelink-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nuelink-com/security/nuelink-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuelink-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuelink.com/
created: '2026-11-19'
description: Nuelink provides a social media scheduling and automation platform that lets creators, e‑commerce sellers, agencies and small businesses publish to 12 social networks from a single dashboard. Users can schedule posts manually, automate publishing from stores, blogs or podcasts, and connect ChatGPT or Claude to generate and queue content. The service includes features such as collections, a unified comments inbox, analytics, and role‑based brand workspaces.
image: https://nuelink.com/img/nuelink-social-share-image.png
json_schemas:
- name: GetApiPublicV1AuthResponse
  property_count: 3
  slug: nuelink-com-get-api-public-v1-auth-response
- name: GetApiPublicV1BrandsResponse
  property_count: 3
  slug: nuelink-com-get-api-public-v1-brands-response
- name: PatchApiPublicV1BrandsResponse
  property_count: 2
  slug: nuelink-com-patch-api-public-v1-brands-response
- name: PatchBrandsBrandidCollectionsCollectionidRequest
  property_count: 4
  slug: nuelink-com-patch-brands-brandid-collections-collectionid-request
- name: PostApiPublicV1BrandsResponse
  property_count: 2
  slug: nuelink-com-post-api-public-v1-brands-response
- name: PostBrandsBrandidCollectionsRequest
  property_count: 5
  slug: nuelink-com-post-brands-brandid-collections-request
jsonld:
- class_count: 21
  name: Nuelink Com Context
  property_count: 12
  slug: nuelink-com-context
layout: provider
modified: '2026-11-19'
name: Nuelink
nav: Providers
network: true
overview: 'Nuelink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media Scheduling, Automation, AI Integration, E-Commerce, and Agency Tools.


  The Nuelink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nuelink''s developer surface includes CLI, changelog, authentication, support, signup flow, pricing, engineering blog, and 35 more developer resources.'
plans:
- name: Nuelink Plans Pricing
  plan_count: 5
  slug: nuelink-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Nuelink Rate Limits
  slug: nuelink-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Nuelink API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: nuelink-com-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 52.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.42
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 62.8
    discoverability: 83.9
    operational_transparency: 54.8
  previous_composite: 54.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nuelink Authentication
  slug: nuelink-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Nuelink Domain Security
  slug: nuelink-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nuelink Vulnerability Disclosure
  slug: nuelink-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nuelink-com
tags:
- Social Media Scheduling
- Automation
- AI Integration
- E-Commerce
- Agency Tools
- Content Management
website: https://nuelink.com/
---
