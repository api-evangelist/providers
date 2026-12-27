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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8716
  human_in_the_loop: 95
  name: Microsoft Deutschland Agentic Access
  operation_count: 18447
  slug: microsoft-deutschland-agentic-access
  summary_line: 18447 operations · 8716 acting · 95 human-in-the-loop
api_count: 1
apis:
- description: Microsoft Graph API provides access to Microsoft 365 services data.
  name: Microsoft Graph
  slug: microsoft-graph
artifact_total: 8
asyncapis:
- description: ''
  name: Microsoft Deutschland Webhooks
  slug: microsoft-deutschland-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-deutschland/agentic-access/microsoft-deutschland-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-deutschland-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/microsoft-deutschland/rules/microsoft-deutschland-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-deutschland-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-deutschland/json-ld/microsoft-deutschland-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-deutschland-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-deutschland/vocabulary/microsoft-deutschland-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-deutschland-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-deutschland/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-deutschland/asyncapi/microsoft-deutschland-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/microsoft-deutschland-webhooks.yml
- group: design
  href: https://artifacts.apis.io/microsoft-deutschland/data-model/microsoft-deutschland-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-deutschland-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-deutschland/errors/microsoft-deutschland-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-deutschland-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-deutschland/conformance/microsoft-deutschland-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-deutschland-conformance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-deutschland/hosts/microsoft-deutschland-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-deutschland-hosts.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-deutschland/security/microsoft-deutschland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-deutschland-domain-security.yml
created: '2026-11-30'
description: Microsoft Deutschland is the German subsidiary of Microsoft Corporation, providing a wide range of software, cloud services, and enterprise solutions to customers in Germany. It offers products such as Microsoft 365, Azure cloud platform, Dynamics 365, and Windows operating systems, along with localized support, consulting, and training services. The organization focuses on digital transformation, security, and compliance for German businesses and public sector entities, adhering to local regulations and data protection standards.
jsonld:
- class_count: 120
  name: Microsoft Deutschland Context
  property_count: 467
  slug: microsoft-deutschland-context
layout: provider
modified: '2026-11-30'
name: Microsoft Deutschland
nav: Providers
network: true
overview: 'Microsoft Deutschland is listed with 1 API on the [APIs.io](https://apis.io/) network: Microsoft Graph. Tagged areas include Company, Microsoft, Cloud, Enterprise, and Germany.


  The Microsoft Deutschland catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Microsoft Deutschland API Rules
  rule_count: 42
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 7
  slug: microsoft-deutschland-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 24.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.97
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 1.7
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: domain-security
  name: Microsoft Deutschland Domain Security
  slug: microsoft-deutschland-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: microsoft-deutschland-create-channel-and-add-members
  slug: microsoft-deutschland-create-channel-and-add-members
  url: https://artifacts.apis.io/microsoft-deutschland/skills/microsoft-deutschland-create-channel-and-add-members.md
- name: microsoft-deutschland-shares-list-columns-create
  slug: microsoft-deutschland-shares-list-columns-create
  url: https://artifacts.apis.io/microsoft-deutschland/skills/microsoft-deutschland-shares-list-columns-create.md
slug: microsoft-deutschland
tags:
- Company
- Microsoft
- Cloud
- Enterprise
- Germany
---
