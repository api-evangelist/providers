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
    consent_identity: signal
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mesmer.co
  baseurl_source: declared
  description: Mesmer API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Mesmer API
  slug: mesmer-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/mesmer/rules/mesmer-rules.yml
  title: ''
  type: Spectral
  url: rules/mesmer-rules.yml
- group: design
  href: https://artifacts.apis.io/mesmer/vocabulary/mesmer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mesmer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mesmer/conformance/mesmer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mesmer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mesmer/llms/mesmer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mesmer-llms.txt
- group: other
  href: https://artifacts.apis.io/mesmer/hosts/mesmer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mesmer-hosts.yml
- group: other
  href: https://artifacts.apis.io/mesmer/vendors/mesmer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mesmer-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://mesmer.co/resources/tag/management
- group: operate
  title: ''
  type: ChangeLog
  url: https://mesmer.co/resources/changelog
- group: auth
  href: https://artifacts.apis.io/mesmer/security/mesmer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mesmer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mesmer.co
- group: docs
  title: ''
  type: Documentation
  url: https://mesmer.co/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mesmer.co/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mesmer.co/terms-of-service
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: no-response
    url: https://api.mesmer.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Mesmer builds an agentic factory for engineering organizations, providing a platform that reads code, tickets, and CI to identify bottlenecks and automatically implements fixes. The tool helps engineering teams accelerate delivery by mapping work, ranking inefficiencies, and delivering code changes directly, aiming to keep teams in the top performance percentile. It offers diagnostics, integrations, and a self‑service portal for continuous improvement across the software development lifecycle.
image: https://mesmer.co/opengraph-image
layout: provider
modified: '2026-12-21'
name: Mesmer
nav: Providers
network: true
overview: 'Mesmer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering Productivity and Tool Integration.


  The Mesmer catalog on APIs.io includes 1 Spectral governance ruleset.


  Mesmer''s developer surface includes changelog, documentation, and 11 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Mesmer API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: mesmer-rules
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 19.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.74
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 13.3
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 14.3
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mesmer Domain Security
  slug: mesmer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mesmer
tags:
- Engineering Productivity
- Tool Integration
website: https://mesmer.co
---
