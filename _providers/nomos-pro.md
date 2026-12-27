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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Nomos Agentic Access
  operation_count: 1
  slug: nomos-pro-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.nomos.pro
  baseurl_source: declared
  description: The Search API from Nomos — 1 operation(s) for search.
  name: Nomos Search API
  slug: nomos-pro-search-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/nomos-pro/capabilities/nomos-pro-capability-edges.yml
  title: Nomos Business Capability Map
  type: CapabilityMap
  url: capabilities/nomos-pro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nomos-pro/agentic-access/nomos-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nomos-pro-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nomos-pro/rules/nomos-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/nomos-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/nomos-pro/conformance/nomos-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nomos-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nomos-pro/llms/nomos-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nomos-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/nomos-pro/well-known/nomos-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nomos-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/nomos-pro/hosts/nomos-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nomos-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/nomos-pro/vendors/nomos-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nomos-pro-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.sing1.nomos.pro/
- group: start
  title: ''
  type: GettingStarted
  url: https://nomos.pro/docs/aprender/onboarding
- group: auth
  href: https://artifacts.apis.io/nomos-pro/security/nomos-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomos-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nomos.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://nomos.pro/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://nomos.pro/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://nomos.pro/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nomos.pro/termos-e-condicoes/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nomos.pro/politica-de-privacidade/
- group: operate
  title: ''
  type: Support
  url: https://nomos.pro/contato/
- group: commercial
  title: ''
  type: Pricing
  url: https://nomos.pro/software-monitoramento-legislativo
created: '2026-11-19'
description: Nomos provides AI‑driven legislative and regulatory monitoring for companies. Its platform automatically tracks official sources, interprets changes, and generates actionable impact notes, reducing manual compliance work. With over 2.1 million legislative items and 5,000+ daily alerts, Nomos offers end‑to‑end automation from detection through response, targeting enterprises needing real‑time regulatory intelligence.
image: https://nomos.pro/favicon.png
layout: provider
modified: '2026-11-19'
name: Nomos
nav: Providers
network: true
overview: 'Nomos publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Search API. Tagged areas include Artificial Intelligence, Regulatory, Compliance, Monitoring, and Legislative.


  The Nomos catalog on APIs.io includes 1 Spectral governance ruleset.


  Nomos'' developer surface includes getting-started guide, documentation, API reference, engineering blog, support, pricing, and 13 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Nomos API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: nomos-pro-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Nomos Domain Security
  slug: nomos-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nomos-pro
tags:
- Artificial Intelligence
- Regulatory
- Compliance
- Monitoring
- Legislative
website: https://nomos.pro/
---
