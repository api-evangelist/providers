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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 32.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Server-side REST API for exporting and generating artifacts from Unlayer designs, managing templates, and validating or converting design JSON.
  name: Unlayer Cloud API
  slug: unlayer-cloud-api
- baseURL: https://api.unlayer.com
  baseurl_source: declared
  description: Unlayer API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Unlayer API
  slug: unlayer-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/unlayer-com/plans/unlayer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unlayer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unlayer-com/rules/unlayer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unlayer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/unlayer-com/json-ld/unlayer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unlayer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/unlayer-com/vocabulary/unlayer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unlayer-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unlayer-com/data-model/unlayer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unlayer-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/unlayer-com/conformance/unlayer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unlayer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unlayer-com/llms/unlayer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unlayer-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/unlayer-com/well-known/unlayer-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unlayer-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/unlayer-com/well-known/unlayer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unlayer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unlayer-com/hosts/unlayer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unlayer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unlayer-com/vendors/unlayer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unlayer-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.unlayer.com/en/
- group: start
  title: ''
  type: Sandbox
  url: https://accounts.unlayer.com/signup/console
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unlayer
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.unlayer.com/changelog
- group: auth
  href: https://artifacts.apis.io/unlayer-com/security/unlayer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unlayer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unlayer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unlayer.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://unlayer.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://unlayer.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unlayer.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unlayer.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unlayer.com/
coverage:
  checked: '2026-11-27'
  detail: API spec requires Bearer token; unauthenticated GET to https://api.unlayer.com/openapi.json returns 401.
  evidence:
  - status: 401
    url: https://api.unlayer.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-27'
description: Unlayer provides an embeddable no‑code content creation platform with builders for emails, landing pages, popups and documents. It offers AI‑assisted design, a rich template library, and developer APIs that let SaaS products embed editors directly. The remote‑first team serves over 1,000 SaaS brands, is SOC 2 Type II compliant, and backs its platform with 99.9 % uptime SLA.
image: https://unlayer.com/images/opengraph-image.png
json_schemas:
- name: GetV3BlocksResponse
  property_count: 3
  slug: unlayer-com-get-v3-blocks-response
- name: GetV3ProjectsIdAiCreditsResponse
  property_count: 5
  slug: unlayer-com-get-v3-projects-id-ai-credits-response
- name: GetV3ProjectsIdAiCreditsWebhooksDeliveriesResponse
  property_count: 8
  slug: unlayer-com-get-v3-projects-id-ai-credits-webhooks-deliveries-response
- name: GetV3ProjectsIdInboxPreviewsUsageResponse
  property_count: 5
  slug: unlayer-com-get-v3-projects-id-inbox-previews-usage-response
- name: GetV3ProjectsIdInboxPreviewsUsageRunsResponse
  property_count: 9
  slug: unlayer-com-get-v3-projects-id-inbox-previews-usage-runs-response
- name: PutV3ProjectsIdAiCreditsSettingsResponse
  property_count: 7
  slug: unlayer-com-put-v3-projects-id-ai-credits-settings-response
jsonld:
- class_count: 19
  name: Unlayer Com Context
  property_count: 45
  slug: unlayer-com-context
layout: provider
modified: '2026-11-27'
name: Unlayer
nav: Providers
network: true
overview: 'Unlayer is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content Creation, No-Code, and Software-as-a-Service.


  The Unlayer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Unlayer''s developer surface includes support, sandbox, changelog, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Unlayer Plans Pricing
  plan_count: 5
  slug: unlayer-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Unlayer API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: unlayer-com-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 37.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unlayer Domain Security
  slug: unlayer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unlayer-com
tags:
- Company
- Content Creation
- No-Code
- Software-as-a-Service
website: https://unlayer.com/
---
