---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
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
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 35.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Getlead lead generation platform, documented at the developer docs.
  name: Getlead API
  slug: getlead-api
- baseURL: https://mcp.getle.ad
  baseurl_source: declared
  description: 'Getlead API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Getlead API
  slug: getle-ad-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/getle-ad/rate-limits/getle-ad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getle-ad-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getle-ad/plans/getle-ad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getle-ad-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getle-ad/rules/getle-ad-rules.yml
  title: ''
  type: Spectral
  url: rules/getle-ad-rules.yml
- group: design
  href: https://artifacts.apis.io/getle-ad/json-ld/getle-ad-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getle-ad-context.jsonld
- group: design
  href: https://artifacts.apis.io/getle-ad/vocabulary/getle-ad-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getle-ad-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getle-ad/data-model/getle-ad-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getle-ad-data-model.yml
- group: design
  href: https://artifacts.apis.io/getle-ad/errors/getle-ad-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getle-ad-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getle-ad/conformance/getle-ad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getle-ad-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getle-ad/llms/getle-ad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getle-ad-llms.txt
- group: agent
  href: https://artifacts.apis.io/getle-ad/well-known/getle-ad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getle-ad-well-known.yml
- group: other
  href: https://artifacts.apis.io/getle-ad/hosts/getle-ad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getle-ad-hosts.yml
- group: other
  href: https://artifacts.apis.io/getle-ad/vendors/getle-ad-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getle-ad-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getle.ad/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://getle.ad/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getle.ad/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getle.ad/pricing
- group: start
  title: ''
  type: Login
  url: https://app.getle.ad/login
- group: docs
  title: ''
  type: Documentation
  url: https://getle.ad/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://getle.ad/changelog
- group: company
  title: ''
  type: Blog
  url: https://getle.ad/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://getle.ad/cold-email-setup
- group: auth
  href: https://artifacts.apis.io/getle-ad/security/getle-ad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getle-ad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getle.ad/
coverage:
  checked: '2026-11-10'
  detail: Documentation is public HTML but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL was found.
  evidence:
  - status: 200
    url: https://getle.ad/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Getlead provides AI‑powered B2B lead generation, email verification, and outreach automation. Their platform scrapes public sources, verifies decision‑maker contacts, and composes personalized cold‑email sequences, helping sales teams fill calendars on autopilot. Pricing starts at $30 per month with no subscription lock‑in, and the service includes a lead database of over 177 million verified contacts.
image: https://getle.ad/opengraph-image?adc968ec6b42ebdf
json_schemas:
- name: PostMcpHealthRequest
  property_count: 4
  slug: getle-ad-post-mcp-health-request
- name: PostMcpRequest
  property_count: 4
  slug: getle-ad-post-mcp-request
jsonld:
- class_count: 2
  name: Getle Ad Context
  property_count: 4
  slug: getle-ad-context
layout: provider
modified: '2026-11-09'
name: Getlead
nav: Providers
network: true
overview: 'Getlead is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lead Generation, Email Automation, B2B Sales, and Artificial Intelligence.


  The Getlead catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Getlead''s developer surface includes pricing, documentation, changelog, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: Getlead Plans Pricing
  plan_count: 7
  slug: getle-ad-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 6
  name: Getlead Rate Limits
  slug: getle-ad-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Getlead API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: getle-ad-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 39.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 75.8
    catalog_earned_first_party: 24.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getle-ad/getle-ad-2026-12-08T212116.png
security:
- kind: domain-security
  name: Getlead Domain Security
  slug: getle-ad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getle-ad
tags:
- Company
- Lead Generation
- Email Automation
- B2B Sales
- Artificial Intelligence
website: https://getle.ad/
---
