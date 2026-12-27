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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Transport Hub Agentic Access
  operation_count: 1
  slug: opentransporthub-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.opentransporthub.com
  baseurl_source: declared
  description: The Health API from Open Transport Hub — 1 operation(s) for health.
  name: Open Transport Hub Health API
  slug: opentransporthub-com-health-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/opentransporthub-com/agentic-access/opentransporthub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opentransporthub-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opentransporthub-com/rules/opentransporthub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/opentransporthub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/opentransporthub-com/json-ld/opentransporthub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opentransporthub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/opentransporthub-com/vocabulary/opentransporthub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opentransporthub-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opentransporthub-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opentransporthub-com/data-model/opentransporthub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opentransporthub-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/opentransporthub-com/conformance/opentransporthub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opentransporthub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opentransporthub-com/llms/opentransporthub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opentransporthub-com-llms.txt
- group: other
  href: https://artifacts.apis.io/opentransporthub-com/hosts/opentransporthub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opentransporthub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/opentransporthub-com/vendors/opentransporthub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opentransporthub-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opentransporthub
- group: auth
  href: https://artifacts.apis.io/opentransporthub-com/security/opentransporthub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentransporthub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opentransporthub.com/
- group: operate
  title: ''
  type: Support
  url: https://opentransporthub.com/
- group: operate
  title: ''
  type: Contact
  url: mailto:info@opentransporthub.com
created: '2026-11-19'
description: Open Transport Hub provides an open registry and routing layer for AI‑powered transport services. It enables transport companies to publish their offerings once, allowing AI agents and business systems to discover and connect directly without system migrations. The platform supports road, air, and warehousing logistics across Europe, offering transparent pricing, data ownership, and integration via a simple MCP endpoint.
jsonld:
- class_count: 5
  name: Opentransporthub Com Context
  property_count: 25
  slug: opentransporthub-com-context
layout: provider
modified: '2026-11-19'
name: Open Transport Hub
nav: Providers
network: true
overview: 'Open Transport Hub publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Health API. Tagged areas include Transport, Artificial Intelligence, Logistics, Marketplace, and Open Source.


  The Open Transport Hub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open Transport Hub''s developer surface includes support and 14 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Open Transport Hub API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: opentransporthub-com-rules
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 22.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 48.8
    developer_ergonomics: 1.7
    discoverability: 69.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Open Transport Hub Domain Security
  slug: opentransporthub-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: opentransporthub-com-getting_started
  url: https://artifacts.apis.io/opentransporthub-com/skills/opentransporthub-com-getting_started.md
slug: opentransporthub-com
tags:
- Transport
- Artificial Intelligence
- Logistics
- Marketplace
- Open Source
website: https://opentransporthub.com/
---
