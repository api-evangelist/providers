---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Emplifi platform, providing access to social media marketing and customer experience features.
  name: Emplifi API
  slug: emplifi-api-2
- description: Emplifi API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Emplifi API
  slug: emplifi-api
artifact_total: 14
asyncapis:
- description: ''
  name: Emplifi Webhooks
  slug: emplifi-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/emplifi/plans/emplifi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emplifi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emplifi/rules/emplifi-rules.yml
  title: ''
  type: Spectral
  url: rules/emplifi-rules.yml
- group: design
  href: https://artifacts.apis.io/emplifi/json-ld/emplifi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emplifi-context.jsonld
- group: design
  href: https://artifacts.apis.io/emplifi/vocabulary/emplifi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emplifi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emplifi/asyncapi/emplifi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/emplifi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/emplifi/data-model/emplifi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emplifi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/emplifi/authentication/emplifi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emplifi-authentication.yml
- group: design
  href: https://artifacts.apis.io/emplifi/conformance/emplifi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emplifi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emplifi/llms/emplifi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emplifi-llms.txt
- group: agent
  href: https://artifacts.apis.io/emplifi/well-known/emplifi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emplifi-well-known.yml
- group: other
  href: https://artifacts.apis.io/emplifi/hosts/emplifi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emplifi-hosts.yml
- group: other
  href: https://artifacts.apis.io/emplifi/vendors/emplifi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emplifi-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://emplifi.io/legal/trust-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emplifi.io/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.emplifi.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.emplifi.io/
- group: auth
  title: ''
  type: Security
  url: https://emplifi.io/legal/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emplifi.io/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://emplifi.io/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://emplifi.io/press/
- group: start
  title: ''
  type: Login
  url: https://account.emplifi.io/login
- group: other
  title: ''
  type: Leadership
  url: https://emplifi.io/leadership/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.emplifi.io/platform/latest/home/release-notes
- group: company
  title: ''
  type: Blog
  url: https://emplifi.io/resources/blog/ugc-creators/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.emplifi.io/platform/latest/home/collaboration-posts-setup-for-better-analytics
- group: docs
  title: ''
  type: Documentation
  url: https://docs.emplifi.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Emplifi
- group: auth
  href: https://artifacts.apis.io/emplifi/security/emplifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emplifi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emplifi.io
created: '2026-12-01'
description: Emplifi provides an AI‑powered omni‑channel customer experience platform that unifies social media marketing, social commerce, and customer care. The solution leverages a single intelligence layer to deliver analytics, content publishing, listening, influencer management and chatbot‑driven service across major social networks, helping enterprises engage customers and drive revenue.
image: https://emplifi.io/wp-content/uploads/2025/01/og-homepage.webp
json_schemas:
- name: PostV13ReviewsRequest
  property_count: 9
  slug: emplifi-post-v13-reviews-request
- name: Post3CareCasesRequest
  property_count: 9
  slug: emplifi-post3-care-cases-request
- name: Post3CollectionsAssetsRequest
  property_count: 9
  slug: emplifi-post3-collections-assets-request
- name: Post3CommunityPostsRequest
  property_count: 8
  slug: emplifi-post3-community-posts-request
- name: Post3FacebookAdsPostsRequest
  property_count: 8
  slug: emplifi-post3-facebook-ads-posts-request
- name: Post3ListeningPostsRequest
  property_count: 8
  slug: emplifi-post3-listening-posts-request
jsonld:
- class_count: 75
  name: Emplifi Context
  property_count: 67
  slug: emplifi-context
layout: provider
modified: '2026-12-01'
name: Emplifi
nav: Providers
network: true
overview: 'Emplifi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Customer Experience, Artificial Intelligence, and Marketing.


  The Emplifi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Emplifi''s developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: Emplifi Plans Pricing
  plan_count: 4
  slug: emplifi-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Emplifi API Rules
  rule_count: 44
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 6
  slug: emplifi-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 48.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.93
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 35.7
    developer_ergonomics: 39.5
    discoverability: 67.9
    operational_transparency: 50.0
  previous_composite: 49.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Emplifi Authentication
  slug: emplifi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Emplifi Domain Security
  slug: emplifi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emplifi
tags:
- Company
- Social Media
- Customer Experience
- Artificial Intelligence
- Marketing
website: https://emplifi.io
---
