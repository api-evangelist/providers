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
    agent_skills: documented
    agentic_access: derived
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
  score: 2.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OOTWOracle Agentic Access
  operation_count: 5
  slug: ootworacle-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Read-only public endpoints for OOTWOracle providing daily AI predictions on psychedelic medicine.
  name: OOTWOracle Public Data API
  slug: ootworacle-public-data-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/ootworacle-com/agentic-access/ootworacle-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ootworacle-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ootworacle-com/rules/ootworacle-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ootworacle-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/ootworacle-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ootworacle-com/security/ootworacle-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ootworacle-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ootworacle-com/conformance/ootworacle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ootworacle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ootworacle-com/llms/ootworacle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ootworacle-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ootworacle-com/well-known/ootworacle-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ootworacle-com-security.txt
- group: auth
  href: https://artifacts.apis.io/ootworacle-com/well-known/ootworacle-com-ootworacle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ootworacle-com-ootworacle-security.txt
- group: agent
  href: https://artifacts.apis.io/ootworacle-com/well-known/ootworacle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ootworacle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ootworacle-com/hosts/ootworacle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ootworacle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ootworacle-com/vendors/ootworacle-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ootworacle-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.ootworacle.com/api-docs
- group: auth
  href: https://artifacts.apis.io/ootworacle-com/security/ootworacle-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ootworacle-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ootworacle-com/security/ootworacle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ootworacle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ootworacle.com/
created: '2026-11-19'
description: OOTWOracle is a consciousness‑infrastructure company focused on AI‑driven psychedelic intelligence. It provides daily FDA prediction reports, AI‑guided psychedelic journeys, research journals, functional mushroom products, and veteran healing programs, covering psilocybin, ibogaine, MDMA and more.
image: https://www.ootworacle.com/og-image.png
layout: provider
modified: '2026-11-19'
name: OOTWOracle
nav: Providers
network: true
overview: 'OOTWOracle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Psychedelics, Health, Research, and Community.


  The OOTWOracle catalog on APIs.io includes 1 Spectral governance ruleset.


  OOTWOracle''s developer surface includes API reference and 14 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: OOTWOracle API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: ootworacle-com-rules
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 12.1
      score: 14.5
      weight: 0.15
    base: 13.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 8.7
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OOTWOracle Domain Security
  slug: ootworacle-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OOTWOracle Vulnerability Disclosure
  slug: ootworacle-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-data
  slug: ootworacle-com-get-data
  url: https://artifacts.apis.io/ootworacle-com/skills/ootworacle-com-get-data.md
slug: ootworacle-com
tags:
- Artificial Intelligence
- Psychedelics
- Health
- Research
- Community
website: https://ootworacle.com/
---
