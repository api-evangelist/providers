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
    markdown_negotiation: true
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
  score: 35.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for IndustryLens features and data access.
  name: IndustryLens API
  slug: industrylens-api
- baseURL: https://api.industry-lens.com
  baseurl_source: declared
  description: 'IndustryLens API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: IndustryLens API
  slug: industry-lens-com-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/industry-lens-com/capabilities/industry-lens-com-capability-edges.yml
  title: IndustryLens Business Capability Map
  type: CapabilityMap
  url: capabilities/industry-lens-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/industry-lens-com/plans/industry-lens-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/industry-lens-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/industry-lens-com/rules/industry-lens-com-rules.yml
  title: ''
  type: Spectral
  url: rules/industry-lens-com-rules.yml
- group: design
  href: https://artifacts.apis.io/industry-lens-com/vocabulary/industry-lens-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/industry-lens-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/industry-lens-com/changelog/industry-lens-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/industry-lens-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/industry-lens-com/conformance/industry-lens-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/industry-lens-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/industry-lens-com/llms/industry-lens-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/industry-lens-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/industry-lens-com/well-known/industry-lens-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/industry-lens-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/industry-lens-com/hosts/industry-lens-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/industry-lens-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/industry-lens-com/vendors/industry-lens-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/industry-lens-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://industry-lens.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://industry-lens.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://industry-lens.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://industry-lens.com/changelog
- group: auth
  href: https://artifacts.apis.io/industry-lens-com/security/industry-lens-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/industry-lens-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://industry-lens.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are HTML without a published OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://industry-lens.com/features/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: IndustryLens provides verified competitive intelligence for B2B SaaS companies, delivering weekly briefings, scored insights, and battlecards across 350+ data sources. Users can track competitor moves, pricing, content, and campaigns, with AI‑enhanced search visibility and confidence layers. The platform offers a free trial and integrates with major CRMs, helping marketing, sales, and product teams stay ahead of market trends.
image: https://industry-lens.com/opengraph-image-12o0cb?2de53e98693eeabb
layout: provider
modified: '2026-11-12'
name: IndustryLens
nav: Providers
network: true
overview: 'IndustryLens is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Competitive Intelligence, B2B SaaS, Sales Enablement, Product Marketing, and Market Intelligence.


  The IndustryLens catalog on APIs.io includes 1 Spectral governance ruleset.


  IndustryLens'' developer surface includes changelog, pricing, and 14 more developer resources.'
plans:
- name: IndustryLens Plans Pricing
  plan_count: 3
  slug: industry-lens-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: IndustryLens API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: industry-lens-com-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 24.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.9
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 24.9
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/industry-lens-com/industry-lens-com-2026-12-08T220425.png
security:
- kind: domain-security
  name: IndustryLens Domain Security
  slug: industry-lens-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: industry-lens-com
tags:
- Competitive Intelligence
- B2B SaaS
- Sales Enablement
- Product Marketing
- Market Intelligence
- Data Monitoring
website: https://industry-lens.com/
---
