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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- conformant_ops: 0
  description: 'Colainsight API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: Colainsight API
  slug: colainsight-com-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/colainsight-com/rules/colainsight-com-rules.yml
  title: ''
  type: Spectral
  url: rules/colainsight-com-rules.yml
- group: design
  href: https://artifacts.apis.io/colainsight-com/vocabulary/colainsight-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/colainsight-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/colainsight-com/conformance/colainsight-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/colainsight-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/colainsight-com/llms/colainsight-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/colainsight-com-llms.txt
- group: other
  href: https://artifacts.apis.io/colainsight-com/hosts/colainsight-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/colainsight-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/colainsight-com/vendors/colainsight-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/colainsight-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.colainsight.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.colainsight.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.colainsight.com/guides/how-cola-is-calculated
- group: company
  title: ''
  type: Blog
  url: https://www.colainsight.com/blog
- group: auth
  href: https://artifacts.apis.io/colainsight-com/security/colainsight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colainsight-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://colainsight.com/
- group: commercial
  href: https://artifacts.apis.io/colainsight-com/terms/colainsight-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/colainsight-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/colainsight-com/privacy/colainsight-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/colainsight-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/colainsight-com/data-license/colainsight-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/colainsight-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.colainsight.com/guides/how-cola-is-calculated
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: COLA Insight provides a Social Security COLA calculator that separates forecasts, partial inflation data, and official decisions, exposing index values, linking claims to their origins, and explaining limitations. The site is designed for quick answers while offering audit‑ready data records, methods, limitations, and sources. It operates without charge, may display advertising, and is not affiliated with any government agency.
layout: provider
modified: '2026-11-04'
name: Colainsight
nav: Providers
network: true
overview: 'Colainsight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Security, COLA, Calculator, Data API, and Medicare.


  The Colainsight catalog on APIs.io includes 1 Spectral governance ruleset.


  Colainsight''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Colainsight API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: colainsight-com-rules
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 19.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 18.9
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Colainsight Domain Security
  slug: colainsight-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: colainsight-com
tags:
- Social Security
- COLA
- Calculator
- Data API
- Medicare
- Educational tools
website: https://colainsight.com/
---
