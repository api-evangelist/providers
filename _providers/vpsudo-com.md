---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: vpsudo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: vpsudo API
  slug: vpsudo-com-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/vpsudo-com/plans/vpsudo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vpsudo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vpsudo-com/rules/vpsudo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vpsudo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vpsudo-com/vocabulary/vpsudo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vpsudo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vpsudo-com/conformance/vpsudo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vpsudo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vpsudo-com/llms/vpsudo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vpsudo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vpsudo-com/hosts/vpsudo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vpsudo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vpsudo-com/vendors/vpsudo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vpsudo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vpsudo-com/security/vpsudo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vpsudo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vpsudo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vpsudo.com/guides
- group: company
  title: ''
  type: Blog
  url: https://vpsudo.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vpsudo.com/privacy
coverage:
  checked: '2026-11-28'
  detail: Provider documentation exists but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved from the API host.
  evidence:
  - status: 404
    url: https://api.vpsudo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: vpsudo is a comparison platform that aggregates and displays pricing, specifications, and features for VPS, bare metal, and GPU hosting providers. It updates daily from provider listings, normalizes specs, and offers affiliate links without charging users. The site includes guides, a blog, and an affiliate disclosure, and respects user privacy with no cookies or tracking.
image: https://assets.vpsudo.com/_og/s/c_Vpsudo,description_~TGl2ZSBwcmljZXMgZm9yIDIsNDgwIHBsYW5zIGZyb20gNzUgcHJvdmlkZXJzLCBmcm9tICQwLjk5L21vLiBDb21wYXJlIHByaWNlLCBDUFUsIFJBTSBhbmQgc3RvcmFnZSBzaWRlIGJ5IHNpZGUu.png
layout: provider
modified: '2026-11-28'
name: vpsudo
nav: Providers
network: true
overview: 'vpsudo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Comparison, VPS, Cloud, Hosting, and Affiliates.


  The vpsudo catalog on APIs.io includes 1 Spectral governance ruleset.


  vpsudo''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: vpsudo Plans Pricing
  plan_count: 15
  slug: vpsudo-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: vpsudo API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: vpsudo-com-rules
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 20.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
- kind: domain-security
  name: vpsudo Domain Security
  slug: vpsudo-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vpsudo-com
tags:
- Comparison
- VPS
- Cloud
- Hosting
- Affiliates
website: https://vpsudo.com/
---
