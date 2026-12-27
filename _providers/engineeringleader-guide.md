---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    auth_clarity: false
    cli: false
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only guide registry API providing metadata about guides, taxonomy, and capabilities. Requires shared‑secret authentication.
  name: Engineeringleader Guide API
  slug: engineeringleader-guide-api-2
- description: 'Engineering Leader Guide API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Engineering Leader Guide API
  slug: engineeringleader-guide-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/engineeringleader-guide/rules/engineeringleader-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/engineeringleader-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/engineeringleader-guide/vocabulary/engineeringleader-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/engineeringleader-guide-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/engineeringleader-guide/conformance/engineeringleader-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/engineeringleader-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/engineeringleader-guide/llms/engineeringleader-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/engineeringleader-guide-llms.txt
- group: other
  href: https://artifacts.apis.io/engineeringleader-guide/hosts/engineeringleader-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engineeringleader-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/engineeringleader-guide/vendors/engineeringleader-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engineeringleader-guide-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://engineeringleader.guide/guides
- group: docs
  title: ''
  type: APIReference
  url: https://engineeringleader.guide/llms.txt
- group: auth
  href: https://artifacts.apis.io/engineeringleader-guide/security/engineeringleader-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engineeringleader-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://engineeringleader.guide/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://engineeringleader.guide/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://engineeringleader.guide/privacy
- group: operate
  title: ''
  type: Support
  url: https://engineeringleader.guide/help
- group: commercial
  href: https://artifacts.apis.io/engineeringleader-guide/terms/engineeringleader-guide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/engineeringleader-guide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/engineeringleader-guide/privacy/engineeringleader-guide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/engineeringleader-guide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/engineeringleader-guide/eligibility/engineeringleader-guide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/engineeringleader-guide-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/engineeringleader-guide/data-license/engineeringleader-guide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/engineeringleader-guide-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: OpenAPI spec at https://engineeringleader.guide/openapi.json describes a different domain (bicycle.guide) and thus does not belong to Engineeringleader Guide.
  evidence:
  - status: 200
    url: https://engineeringleader.guide/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: 'Engineering Leader Guide is a Bicycle LLC brand offering a travel‑guide style collection of engineering leadership resources. Engineering leadership is its own discipline, and most of it is learned the hard way. This is the travel‑guide version: we read Apollo and Mission Control, Skunk Works, the software‑management canon, and the people building frontier AI, planned the route, and marked every stop worth making — honest about where they disagree, grounded in research, made to stick.'
image: https://engineeringleader.guide/opengraph-image-1oy18k?29435694197f5727
layout: provider
modified: '2026-11-06'
name: Engineering Leader Guide
nav: Providers
network: true
overview: 'Engineering Leader Guide is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, Leadership, Guides, Bicycle, and Software.


  The Engineering Leader Guide catalog on APIs.io includes 1 Spectral governance ruleset.


  Engineering Leader Guide''s developer surface includes documentation, API reference, support, and 14 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Engineering Leader Guide API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: engineeringleader-guide-rules
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 19.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.43
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Engineering Leader Guide Authentication
  slug: engineeringleader-guide-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Engineering Leader Guide Domain Security
  slug: engineeringleader-guide-domain-security
  summary_line: TLSv1.3 · HSTS
slug: engineeringleader-guide
tags:
- Engineering
- Leadership
- Guides
- Bicycle
- Software
website: https://engineeringleader.guide/
---
