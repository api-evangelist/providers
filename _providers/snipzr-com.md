---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Snipzr URL shortener API as documented
  name: Snipzr API
  slug: snipzr-api
- baseURL: https://api.snipzr.com
  baseurl_source: declared
  description: 'Snipzr API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Snipzr API
  slug: snipzr-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/snipzr-com/plans/snipzr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snipzr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snipzr-com/rules/snipzr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/snipzr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/snipzr-com/json-ld/snipzr-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snipzr-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/snipzr-com/vocabulary/snipzr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snipzr-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/snipzr-com/data-model/snipzr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snipzr-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/snipzr-com/conformance/snipzr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snipzr-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/snipzr-com/hosts/snipzr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snipzr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/snipzr-com/vendors/snipzr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snipzr-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.snipzr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.snipzr.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.snipzr.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/snipzr-com/security/snipzr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snipzr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snipzr.com/
created: '2026-11-24'
description: Snipzr provides a URL shortener and link management platform that offers never‑expiring short links, detailed analytics without cookies, custom domain support, and integrations with popular services. It targets individuals and teams with free and paid plans, emphasizing privacy, no ads, and robust API access for developers.
json_schemas:
- name: GetV1UrlsResponse
  property_count: 1
  slug: snipzr-com-get-v1-urls-response
- name: GetV1UsageResponse
  property_count: 2
  slug: snipzr-com-get-v1-usage-response
- name: PatchUrlsSlugRequest
  property_count: 4
  slug: snipzr-com-patch-urls-slug-request
- name: PatchV1UrlsSlugRequest
  property_count: 4
  slug: snipzr-com-patch-v1-urls-slug-request
- name: PostUrlsBatchResponse
  property_count: 3
  slug: snipzr-com-post-urls-batch-response
- name: PostUrlsRequest
  property_count: 4
  slug: snipzr-com-post-urls-request
jsonld:
- class_count: 21
  name: Snipzr Com Context
  property_count: 16
  slug: snipzr-com-context
layout: provider
modified: '2026-11-24'
name: Snipzr
nav: Providers
network: true
overview: 'Snipzr is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include URL Shorteners, Link Management, Analytics, and Privacy.


  The Snipzr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Snipzr''s developer surface includes documentation, getting-started guide, and 11 more developer resources.'
plans:
- name: Snipzr Plans Pricing
  plan_count: 1
  slug: snipzr-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Snipzr API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: snipzr-com-rules
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 23.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.35
  coverage:
    artifact_dirs: 16
    catalog_earned: 58.8
    catalog_earned_first_party: 8.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 20.9
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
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
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snipzr Domain Security
  slug: snipzr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snipzr-com
tags:
- URL Shorteners
- Link Management
- Analytics
- Privacy
website: https://snipzr.com/
---
