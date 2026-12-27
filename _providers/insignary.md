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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Insignary Agentic Access
  operation_count: 1
  slug: insignary-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://apollo.insignary.com
  baseurl_source: declared
  description: The Auth API from Insignary, for auth.
  name: Insignary Auth API
  slug: insignary-auth-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/insignary/vocabulary/insignary-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insignary-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/insignary/data-model/insignary-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insignary-data-model.yml
- group: agent
  href: https://artifacts.apis.io/insignary/agentic-access/insignary-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/insignary-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/insignary/rules/insignary-rules.yml
  title: ''
  type: Spectral
  url: rules/insignary-rules.yml
- group: agent
  href: https://artifacts.apis.io/insignary/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/insignary/errors/insignary-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/insignary-problem-types.yml
- group: design
  href: https://artifacts.apis.io/insignary/conformance/insignary-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insignary-conformance.yml
- group: other
  href: https://artifacts.apis.io/insignary/hosts/insignary-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insignary-hosts.yml
- group: auth
  href: https://artifacts.apis.io/insignary/security/insignary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insignary-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insignary.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insignary.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insignary.com/terms-of-use
created: '2026-12-04'
description: Insignary provides end‑to‑end software composition analysis solutions that help organizations identify open‑source components, known vulnerabilities, license risks, and AI‑generated code issues across their codebases and binaries. Their Clarity product suite offers on‑demand SBOM generation, continuous vulnerability monitoring, and risk detection for third‑party and AI‑generated code, enabling secure software supply chains and compliance with licensing and security policies.
json_schemas:
- name: response
  property_count: 0
  slug: insignary-response
layout: provider
modified: '2026-12-04'
name: Insignary
nav: Providers
network: true
overview: 'Insignary publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Auth API. Tagged areas include Company, Software Composition Analysis, Open Source, SBOM, and Security.


  The Insignary catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Insignary API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: insignary-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 43.3
    developer_ergonomics: 6.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/insignary/insignary-2026-12-08T220734.png
security:
- kind: domain-security
  name: Insignary Domain Security
  slug: insignary-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insignary
tags:
- Company
- Software Composition Analysis
- Open Source
- SBOM
- Security
- Compliance
website: https://insignary.com/
---
