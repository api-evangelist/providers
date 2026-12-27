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
  name: RoboSelect360 Agentic Access
  operation_count: 1
  slug: roboselect360-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Humanoid robot supply-chain and deployment intelligence API.
  name: RoboSelect360 API
  slug: roboselect360-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/roboselect360-com/agentic-access/roboselect360-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roboselect360-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/roboselect360-com/rules/roboselect360-com-rules.yml
  title: ''
  type: Spectral
  url: rules/roboselect360-com-rules.yml
- group: design
  href: https://artifacts.apis.io/roboselect360-com/errors/roboselect360-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roboselect360-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roboselect360-com/conformance/roboselect360-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roboselect360-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roboselect360-com/llms/roboselect360-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roboselect360-com-llms.txt
- group: other
  href: https://artifacts.apis.io/roboselect360-com/hosts/roboselect360-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roboselect360-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roboselect360-com/vendors/roboselect360-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roboselect360-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/roboselect360-com/security/roboselect360-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roboselect360-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roboselect360.com/
- group: docs
  title: ''
  type: Documentation
  url: https://roboselect360.com/api-rest.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.roboselect360.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://roboselect360.com/api-mcp.html
- group: commercial
  title: ''
  type: Pricing
  url: https://roboselect360.com/tarifs.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roboselect360.com/cgv.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roboselect360.com/politique-confidentialite.html
created: '2026-11-23'
description: RoboSelect360 SASU provides a comprehensive platform for selecting and piloting humanoid robots. The site offers a catalogue, comparison tools, and a free MCP connector for AI assistants like Claude, ChatGPT, Perplexity, and Kimi. Users can describe their tasks to receive structured project briefs, cost analyses, and regulatory guidance, facilitating informed decisions on robot deployment. The service emphasizes independent analysis, transparent pricing, and support for pilot projects across various industries.
layout: provider
modified: '2026-11-23'
name: RoboSelect360
nav: Providers
network: true
overview: 'RoboSelect360 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The RoboSelect360 catalog on APIs.io includes 1 Spectral governance ruleset.


  RoboSelect360''s developer surface includes documentation, API reference, getting-started guide, pricing, and 11 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: RoboSelect360 API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: roboselect360-com-rules
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 18.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.63
  coverage:
    artifact_dirs: 14
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    agentic_access: derived
    conformance: derived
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
  name: RoboSelect360 Domain Security
  slug: roboselect360-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: roboselect360-com
tags:
- Company
website: https://roboselect360.com/
---
