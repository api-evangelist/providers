---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 15.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only search and retrieval for published Lawn Care Center content.
  name: Lawn Care Center API
  slug: lawn-care-center-api
- description: 'Lawn Care Center API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Lawn Care Center API
  slug: lawncare-center-api
artifact_total: 6
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lawncare.center/privacy-policy
- group: design
  href: https://artifacts.apis.io/lawncare-center/rules/lawncare-center-rules.yml
  title: ''
  type: Spectral
  url: rules/lawncare-center-rules.yml
- group: design
  href: https://artifacts.apis.io/lawncare-center/json-ld/lawncare-center-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lawncare-center-context.jsonld
- group: design
  href: https://artifacts.apis.io/lawncare-center/vocabulary/lawncare-center-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lawncare-center-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lawncare-center/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lawncare-center/data-model/lawncare-center-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lawncare-center-data-model.yml
- group: design
  href: https://artifacts.apis.io/lawncare-center/conformance/lawncare-center-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lawncare-center-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lawncare-center/llms/lawncare-center-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lawncare-center-llms.txt
- group: other
  href: https://artifacts.apis.io/lawncare-center/hosts/lawncare-center-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lawncare-center-hosts.yml
- group: other
  href: https://artifacts.apis.io/lawncare-center/vendors/lawncare-center-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lawncare-center-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lawncare.center/terms-of-service
- group: auth
  href: https://artifacts.apis.io/lawncare-center/security/lawncare-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawncare-center-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lawncare.center/
- group: docs
  title: ''
  type: Documentation
  url: https://lawncare.center/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://lawncare.center/docs/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://lawncare.center/docs/getting-started/overview
- group: operate
  title: ''
  type: HelpCenter
  url: https://lawncare.center/docs/
created: '2026-11-14'
description: Lawn Care Center provides practical, science‑backed lawn care guides for homeowners. Its mission is to help anyone maintain a healthy, beautiful lawn with clear, research‑based instructions. Content is curated from trusted sources such as university extension programs and turfgrass science, offering seasonal care tips, pest management, weed control, fertilization, and equipment advice. The site also offers an API for accessing articles, guides, and resources programmatically, supporting developers building lawn‑care related applications.
image: https://lawncare.center/images/default-lawn-hero.jpg
json_schemas:
- name: GetApiV1Response
  property_count: 2
  slug: lawncare-center-get-api-v1-response
jsonld:
- class_count: 1
  name: Lawncare Center Context
  property_count: 2
  slug: lawncare-center-context
layout: provider
modified: '2026-11-14'
name: Lawn Care Center
nav: Providers
network: true
overview: 'Lawn Care Center is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Lawn Care, Gardening, Home Improvement, DIY, and Outdoors.


  The Lawn Care Center catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lawn Care Center''s developer surface includes documentation, API reference, getting-started guide, and 14 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Lawn Care Center API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: lawncare-center-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 24.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.53
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 38.8
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lawncare-center/lawncare-center-2026-12-08T224035.png
security:
- kind: domain-security
  name: Lawn Care Center Domain Security
  slug: lawncare-center-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lawncare-center
tags:
- Lawn Care
- Gardening
- Home Improvement
- DIY
- Outdoors
website: https://lawncare.center/
---
