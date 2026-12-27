---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://trustgrowth.ai
  baseurl_source: declared
  description: TrustGrowth API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: TrustGrowth API
  slug: trustgrowth-ai-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/trustgrowth-ai/capabilities/trustgrowth-ai-capability-edges.yml
  title: TrustGrowth Business Capability Map
  type: CapabilityMap
  url: capabilities/trustgrowth-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/trustgrowth-ai/plans/trustgrowth-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustgrowth-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trustgrowth-ai/rules/trustgrowth-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/trustgrowth-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/trustgrowth-ai/json-ld/trustgrowth-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trustgrowth-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/trustgrowth-ai/vocabulary/trustgrowth-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trustgrowth-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trustgrowth-ai/data-model/trustgrowth-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trustgrowth-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/trustgrowth-ai/changelog/trustgrowth-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trustgrowth-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/trustgrowth-ai/conformance/trustgrowth-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustgrowth-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustgrowth-ai/llms/trustgrowth-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustgrowth-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/trustgrowth-ai/well-known/trustgrowth-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustgrowth-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustgrowth-ai/hosts/trustgrowth-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustgrowth-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/trustgrowth-ai/vendors/trustgrowth-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trustgrowth-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://trustgrowth.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://trustgrowth.ai/changelog
- group: auth
  href: https://artifacts.apis.io/trustgrowth-ai/security/trustgrowth-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustgrowth-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustgrowth.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://trustgrowth.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://trustgrowth.ai/developers/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://trustgrowth.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://trustgrowth.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://trustgrowth.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://trustgrowth.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustgrowth.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustgrowth.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://trustgrowth.ai/mcp
  - status: 200
    url: https://trustgrowth.ai/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: TrustGrowth provides an AI‑driven growth engine that audits website SEO, E‑E‑A‑T, and content strategy by connecting to Google Search Console and other signals. It delivers public scorecards, proof pages, and actionable recommendations across free, starter, pro, and enterprise plans, helping founders and agencies measure and improve AI and search visibility.
image: https://trustgrowth.ai/og/home.png?v=30fce8580c
json_schemas:
- name: GetApiV1ProofsTrustgrowthResponse
  property_count: 15
  slug: trustgrowth-ai-get-api-v1-proofs-trustgrowth-response
- name: GetApiV1SitesSlugIssuesResponse
  property_count: 15
  slug: trustgrowth-ai-get-api-v1-sites-slug-issues-response
- name: GetApiV1SitesSlugScoreResponse
  property_count: 4
  slug: trustgrowth-ai-get-api-v1-sites-slug-score-response
- name: GetApiV1SitesSlugVisibilityResponse
  property_count: 20
  slug: trustgrowth-ai-get-api-v1-sites-slug-visibility-response
- name: GetWellKnownOauthAuthorizationServerResponse
  property_count: 4
  slug: trustgrowth-ai-get-well-known-oauth-authorization-server-response
- name: PostApiV1SitesSlugContentEntryuidPackageResponse
  property_count: 5
  slug: trustgrowth-ai-post-api-v1-sites-slug-content-entryuid-package-response
jsonld:
- class_count: 7
  name: Trustgrowth Ai Context
  property_count: 39
  slug: trustgrowth-ai-context
layout: provider
modified: '2026-11-27'
name: TrustGrowth
nav: Providers
network: true
overview: 'TrustGrowth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Growth, Analytics, and Marketing.


  The TrustGrowth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TrustGrowth''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: TrustGrowth Plans Pricing
  plan_count: 3
  slug: trustgrowth-ai-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: TrustGrowth API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: trustgrowth-ai-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 38.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 38.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrustGrowth Domain Security
  slug: trustgrowth-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trustgrowth-ai
tags:
- Artificial Intelligence
- SEO
- Growth
- Analytics
- Marketing
website: https://trustgrowth.ai/
---
