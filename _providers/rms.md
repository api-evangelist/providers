---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 202
  human_in_the_loop: 0
  name: Moody's RMS Agentic Access
  operation_count: 383
  slug: rms-agentic-access
  summary_line: 383 operations · 202 acting
api_count: 1
apis:
- baseURL: https://api-euw1.rms.com/riskmodeler
  baseurl_source: declared
  description: Risk Modeler 2.0 public API for Moody's RMS.
  name: Risk Modeler API
  slug: risk-modeler-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/rms/capabilities/rms-capability-edges.yml
  title: Moody's RMS Business Capability Map
  type: CapabilityMap
  url: capabilities/rms-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rms/agentic-access/rms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rms-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rms/rules/rms-rules.yml
  title: ''
  type: Spectral
  url: rules/rms-rules.yml
- group: design
  href: https://artifacts.apis.io/rms/json-ld/rms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rms-context.jsonld
- group: design
  href: https://artifacts.apis.io/rms/vocabulary/rms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rms-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rms/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rms/data-model/rms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rms-data-model.yml
- group: design
  href: https://artifacts.apis.io/rms/errors/rms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rms-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rms/conformance/rms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rms/well-known/rms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rms-well-known.yml
- group: other
  href: https://artifacts.apis.io/rms/hosts/rms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rms-hosts.yml
- group: other
  href: https://artifacts.apis.io/rms/vendors/rms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rms-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rms.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.rms.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RMS
- group: auth
  href: https://artifacts.apis.io/rms/authentication/rms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rms-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rms/security/rms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moodys.com/
created: '2026-11-09'
description: Moody's RMS provides advanced insurance risk solutions, combining decades of expertise with cutting‑edge technology. It offers modeling, analytics, and data services for property, casualty, life, and specialty lines, helping insurers navigate complexity, capitalize on emerging opportunities, and manage risk with confidence. The platform integrates catastrophe modeling, underwriting tools, capital management, and cyber‑risk capabilities to support insurers worldwide.
json_schemas:
- name: Address
  property_count: 65
  slug: rms-address
- name: LocationEqDetail
  property_count: 198
  slug: rms-location-eq-detail
- name: LocationFlDetail
  property_count: 99
  slug: rms-location-fl-detail
- name: LocationFrDetail
  property_count: 131
  slug: rms-location-fr-detail
- name: LocationToDetail
  property_count: 67
  slug: rms-location-to-detail
- name: LocationWsDetail
  property_count: 126
  slug: rms-location-ws-detail
jsonld:
- class_count: 120
  name: Rms Context
  property_count: 884
  slug: rms-context
layout: provider
modified: '2026-11-09'
name: Moody's RMS
nav: Providers
network: true
overview: 'Moody''s RMS is listed with 1 API on the [APIs.io](https://apis.io/) network: Risk Modeler API. Tagged areas include Insurance, Risk Management, Modeling, Analytics, and Technology.


  The Moody''s RMS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Moody''s RMS''s developer surface includes engineering blog, documentation, authentication, and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Moody's RMS API Rules
  rule_count: 61
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 19
  slug: rms-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 16.6
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.32
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 25.0
    discoverability: 62.5
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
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
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Moody's RMS Authentication
  slug: rms-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Moody's RMS Domain Security
  slug: rms-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: rms-create-account
  slug: rms-create-account
  url: https://artifacts.apis.io/rms/skills/rms-create-account.md
- name: rms-create-and-process-portfolio
  slug: rms-create-and-process-portfolio
  url: https://artifacts.apis.io/rms/skills/rms-create-and-process-portfolio.md
- name: rms-create-and-retrieve-portfolio
  slug: rms-create-and-retrieve-portfolio
  url: https://artifacts.apis.io/rms/skills/rms-create-and-retrieve-portfolio.md
- name: rms-workflow-management
  slug: rms-workflow-management
  url: https://artifacts.apis.io/rms/skills/rms-workflow-management.md
slug: rms
tags:
- Insurance
- Risk Management
- Modeling
- Analytics
- Technology
- Company
website: https://www.moodys.com/
---
