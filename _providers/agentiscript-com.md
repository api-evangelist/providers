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
    agent_card: flavored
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
  score: 3.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AgentiScript Agentic Access
  operation_count: 4
  slug: agentiscript-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: Public API for AgentiScript concepts and data.
  name: AgentiScript Public API
  slug: agentiscript-public-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/agentiscript-com/agentic-access/agentiscript-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentiscript-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentiscript-com/rules/agentiscript-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentiscript-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentiscript-com/errors/agentiscript-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentiscript-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentiscript-com/conformance/agentiscript-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentiscript-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentiscript-com/llms/agentiscript-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentiscript-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agentiscript-com/a2a/agentiscript-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentiscript-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/agentiscript-com/hosts/agentiscript-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentiscript-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentiscript-com/vendors/agentiscript-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentiscript-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentiscript.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentiscript.com/legal/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://agentiscript.com/developers/
- group: auth
  href: https://artifacts.apis.io/agentiscript-com/security/agentiscript-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentiscript-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentiscript.com/
- group: commercial
  href: https://artifacts.apis.io/agentiscript-com/terms/agentiscript-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentiscript-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentiscript-com/privacy/agentiscript-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentiscript-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentiscript-com/eligibility/agentiscript-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentiscript-com-eligibility.yml
created: '2026-11-01'
description: AgentiScript provides an open visual language for the agentic economy, enabling shared meaning for concepts, ideas, processes, and relationships. It offers tokenization and agentification to give digital form and precise identity to intangible assets, supporting both humans and AI agents to discover, understand, and use them together. The platform is built as a public good, integrating with the XRP Ledger for payments while remaining open and extensible.
layout: provider
modified: '2026-11-01'
name: AgentiScript
nav: Providers
network: true
overview: 'AgentiScript is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Source, Visual Language, Agentic Economy, Tokenization, and Artificial Intelligence.


  The AgentiScript catalog on APIs.io includes 1 Spectral governance ruleset.


  AgentiScript''s developer surface includes API reference and 15 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: AgentiScript API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: agentiscript-com-rules
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.65
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentiscript-com/agentiscript-com-2026-12-08T091721.png
security:
- kind: domain-security
  name: AgentiScript Domain Security
  slug: agentiscript-com-domain-security
  summary_line: TLSv1.3
slug: agentiscript-com
tags:
- Open Source
- Visual Language
- Agentic Economy
- Tokenization
- Artificial Intelligence
website: https://agentiscript.com/
---
