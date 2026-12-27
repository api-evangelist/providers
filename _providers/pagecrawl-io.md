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
  band_gated_from: agent-native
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
    event_surface_described: verified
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
  score: 38.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'PageCrawl.io API as documented publicly: 24 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PageCrawl.io API
  slug: pagecrawl-io-api
artifact_total: 13
asyncapis:
- description: ''
  name: Pagecrawl Io Webhooks
  slug: pagecrawl-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/pagecrawl-io/plans/pagecrawl-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagecrawl-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pagecrawl-io/rules/pagecrawl-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pagecrawl-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pagecrawl-io/json-ld/pagecrawl-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagecrawl-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagecrawl-io/vocabulary/pagecrawl-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagecrawl-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pagecrawl-io/asyncapi/pagecrawl-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pagecrawl-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pagecrawl-io/data-model/pagecrawl-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagecrawl-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pagecrawl-io/conformance/pagecrawl-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagecrawl-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagecrawl-io/llms/pagecrawl-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagecrawl-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/pagecrawl-io/well-known/pagecrawl-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pagecrawl-io-security.txt
- group: auth
  href: https://artifacts.apis.io/pagecrawl-io/well-known/pagecrawl-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pagecrawl-io-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/pagecrawl-io/well-known/pagecrawl-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagecrawl-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagecrawl-io/hosts/pagecrawl-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagecrawl-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagecrawl-io/vendors/pagecrawl-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagecrawl-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagecrawl.io/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://pagecrawl.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagecrawl.io/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://pagecrawl.io/use-cases/release-notes
- group: company
  title: ''
  type: Blog
  url: https://pagecrawl.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://pagecrawl.io/app/auth/register?plan=free
- group: commercial
  title: ''
  type: Pricing
  url: https://pagecrawl.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://pagecrawl.io/help/features/article/advanced-configuration
- group: docs
  title: ''
  type: APIReference
  url: https://pagecrawl.io/developers
- group: auth
  href: https://artifacts.apis.io/pagecrawl-io/security/pagecrawl-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pagecrawl-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pagecrawl-io/security/pagecrawl-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagecrawl-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagecrawl.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pagecrawl.io/help
coverage:
  checked: '2026-11-20'
  detail: OAuth protected resource endpoints return 401, indicating the API requires authentication.
  evidence:
  - status: 401
    url: https://mcp.pagecrawl.io/.well-known/oauth-protected-resource
  reason: auth-required
  state: gated
created: '2026-11-20'
description: PageCrawl.io provides AI‑enhanced website change monitoring. It captures page snapshots, detects content changes, and generates concise AI‑written summaries. Users can run fast one‑minute checks or deeper browser‑rendered checks, with tamper‑evident archives stored in EU data centres. Founded in 2018 by Laurynas Sakalauskas in Lithuania, the service targets developers, SEO analysts, and businesses needing automated change alerts.
image: https://pagecrawl.io/images/logo.png
json_schemas:
- name: GetApiIngestDataA1B2C3D4E5F6G7H8I9J0K1L2Response
  property_count: 5
  slug: pagecrawl-io-get-api-ingest-data-a1-b2-c3-d4-e5-f6-g7-h8-i9-j0-k1-l2-response
- name: GetApiIngestMyKpiSourceResponse
  property_count: 5
  slug: pagecrawl-io-get-api-ingest-my-kpi-source-response
- name: GetApiPagesResponse
  property_count: 8
  slug: pagecrawl-io-get-api-pages-response
- name: PostApiHooksRequest
  property_count: 3
  slug: pagecrawl-io-post-api-hooks-request
- name: PostApiPagesRequest
  property_count: 4
  slug: pagecrawl-io-post-api-pages-request
- name: PutApiPagesIdRequest
  property_count: 4
  slug: pagecrawl-io-put-api-pages-id-request
jsonld:
- class_count: 15
  name: Pagecrawl Io Context
  property_count: 26
  slug: pagecrawl-io-context
layout: provider
modified: '2026-11-20'
name: PageCrawl.io
nav: Providers
network: true
overview: 'PageCrawl.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Monitoring, Artificial Intelligence, Change Detection, and Software-as-a-Service.


  The PageCrawl.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PageCrawl.io''s developer surface includes changelog, engineering blog, signup flow, pricing, getting-started guide, API reference, documentation, and 19 more developer resources.'
plans:
- name: PageCrawl.io Plans Pricing
  plan_count: 4
  slug: pagecrawl-io-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: PageCrawl.io API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: pagecrawl-io-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 41.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 32.9
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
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
- kind: domain-security
  name: PageCrawl.io Domain Security
  slug: pagecrawl-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PageCrawl.io Vulnerability Disclosure
  slug: pagecrawl-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pagecrawl-io
tags:
- Company
- Monitoring
- Artificial Intelligence
- Change Detection
- Software-as-a-Service
website: https://pagecrawl.io/
---
