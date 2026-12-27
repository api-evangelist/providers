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
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/wentland-io/rules/wentland-io-rules.yml
  title: ''
  type: Spectral
  url: rules/wentland-io-rules.yml
- group: design
  href: https://artifacts.apis.io/wentland-io/vocabulary/wentland-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wentland-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wentland-io/conformance/wentland-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wentland-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wentland-io/llms/wentland-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wentland-io-llms.txt
- group: other
  href: https://artifacts.apis.io/wentland-io/hosts/wentland-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wentland-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/wentland-io/vendors/wentland-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wentland-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/wentland-io/packages/wentland-io-packages.yml
  title: ''
  type: SDKs
  url: packages/wentland-io-packages.yml
- group: build
  href: https://artifacts.apis.io/wentland-io/packages/wentland-io-packages.yml
  title: ''
  type: Packages
  url: packages/wentland-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/wentland-io/security/wentland-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wentland-io-domain-security.yml
coverage:
  checked: '2026-12-25'
  detail: 'Marked dead 2026-12-25: wentland.io answers https with nothing and http with a 404; no company site was found. The enrichment pass took akamai.com as its website, which is a different company.'
  evidence:
  - status: '404'
    url: https://wentland.io
  reason: defunct
  state: none
created: '2026-12-24'
description: 'wentland.io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-24'
name: wentland.io
nav: Providers
network: true
overview: 'wentland.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The wentland.io catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: wentland.io API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: wentland-io-rules
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 7.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.37
  coverage:
    artifact_dirs: 14
    catalog_earned: 20.8
    catalog_earned_first_party: 0.0
    catalog_gap: 94.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: no_resolvable_host
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: wentland.io Domain Security
  slug: wentland-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: wentland-io
tags:
- Company
---
