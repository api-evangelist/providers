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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 2.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Findmetry Agentic Access
  operation_count: 2
  slug: findmetry-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Side-effect-free API for discovering Findmetry capabilities and preparing a human-confirmed diagnostic request handoff.
  name: Findmetry Agent Handoff API
  slug: findmetry-agent-handoff-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/findmetry-com/agentic-access/findmetry-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/findmetry-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/findmetry-com/rules/findmetry-com-rules.yml
  title: ''
  type: Spectral
  url: rules/findmetry-com-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://findmetry.com/contact/
- group: design
  href: https://artifacts.apis.io/findmetry-com/errors/findmetry-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/findmetry-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/findmetry-com/conformance/findmetry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findmetry-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/findmetry-com/llms/findmetry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findmetry-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/findmetry-com/well-known/findmetry-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/findmetry-com-security.txt
- group: agent
  href: https://artifacts.apis.io/findmetry-com/well-known/findmetry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findmetry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/findmetry-com/hosts/findmetry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findmetry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/findmetry-com/vendors/findmetry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findmetry-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://findmetry.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/findmetry-com/security/findmetry-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/findmetry-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/findmetry-com/security/findmetry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findmetry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findmetry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://findmetry.com/about/
- group: start
  title: ''
  type: GettingStarted
  url: https://findmetry.com/guides/
- group: operate
  title: ''
  type: Support
  url: https://findmetry.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findmetry.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findmetry.com/privacy/
created: '2026-11-08'
description: Findmetry provides independent technical website diagnostics, focusing on evidence-first analysis, verification, and clear remediation. The service investigates website problems, verifies actual issues, and delivers actionable next steps, emphasizing observed facts over claims.
image: https://findmetry.com/logo.png
layout: provider
modified: '2026-11-08'
name: Findmetry
nav: Providers
network: true
overview: 'Findmetry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Websites, Diagnostics, Evidence, Technical, and Services.


  The Findmetry catalog on APIs.io includes 1 Spectral governance ruleset.


  Findmetry''s developer surface includes API reference, documentation, getting-started guide, support, and 15 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Findmetry API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: findmetry-com-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 21.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.27
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 23.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Findmetry Domain Security
  slug: findmetry-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Findmetry Vulnerability Disclosure
  slug: findmetry-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: findmetry-com
tags:
- Websites
- Diagnostics
- Evidence
- Technical
- Services
website: https://findmetry.com/
---
