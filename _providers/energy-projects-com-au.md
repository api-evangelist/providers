---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Energy Projects AU Agentic Access
  operation_count: 2
  slug: energy-projects-com-au-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://energy-projects.com.au
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Energy Projects AU — 1 operation(s) for health.
  name: Energy Projects AU Health API
  slug: energy-projects-com-au-health-api
- baseURL: https://energy-projects.com.au
  baseurl_source: declared
  description: The Solar Assessments API from Energy Projects AU — 1 operation(s) for solar assessments.
  name: Energy Projects AU Solar Assessments API
  slug: energy-projects-com-au-solar-assessments-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/energy-projects-com-au/llms/energy-projects-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/energy-projects-com-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/energy-projects-com-au/agentic-access/energy-projects-com-au-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/energy-projects-com-au-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/energy-projects-com-au/rules/energy-projects-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/energy-projects-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/energy-projects-com-au/json-ld/energy-projects-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/energy-projects-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/energy-projects-com-au/vocabulary/energy-projects-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/energy-projects-com-au-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/energy-projects-com-au/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/energy-projects-com-au/data-model/energy-projects-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/energy-projects-com-au-data-model.yml
- group: design
  href: https://artifacts.apis.io/energy-projects-com-au/errors/energy-projects-com-au-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/energy-projects-com-au-problem-types.yml
- group: design
  href: https://artifacts.apis.io/energy-projects-com-au/conformance/energy-projects-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/energy-projects-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/energy-projects-com-au/well-known/energy-projects-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/energy-projects-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/energy-projects-com-au/hosts/energy-projects-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/energy-projects-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/energy-projects-com-au/vendors/energy-projects-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/energy-projects-com-au-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://energy-projects.com.au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://energy-projects.com.au/privacy
- group: auth
  href: https://artifacts.apis.io/energy-projects-com-au/security/energy-projects-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energy-projects-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://energy-projects.com.au/
- group: commercial
  href: https://artifacts.apis.io/energy-projects-com-au/terms/energy-projects-com-au-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/energy-projects-com-au-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/energy-projects-com-au/privacy/energy-projects-com-au-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/energy-projects-com-au-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/energy-projects-com-au/eligibility/energy-projects-com-au-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/energy-projects-com-au-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://energy-projects.com.au/.well-known/agent-skills/index.json
created: '2026-11-06'
description: Energy Projects AU provides commercial solar assessments and project‑development advice for New South Wales businesses. Their service checks roof capacity and generation, reviews electricity use and site constraints, and offers detailed proposals. They also guide clients through solar project planning and implementation.
image: https://energy-projects.com.au/energy-projects-app-logo.png
json_schemas:
- name: SolarAssessmentInput
  property_count: 5
  slug: energy-projects-com-au-solar-assessment-input
- name: SolarAssessment
  property_count: 11
  slug: energy-projects-com-au-solar-assessment
jsonld:
- class_count: 2
  name: Energy Projects Com Au Context
  property_count: 16
  slug: energy-projects-com-au-context
layout: provider
modified: '2026-11-06'
name: Energy Projects AU
nav: Providers
network: true
overview: 'Energy Projects AU publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Health API and Solar Assessments API. Tagged areas include Solar, Energy, Commercial, Australia, and Renewables.


  The Energy Projects AU catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Energy Projects AU Plans Pricing
  plan_count: 0
  slug: energy-projects-com-au-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Energy Projects AU Rate Limits
  slug: energy-projects-com-au-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Energy Projects AU API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: energy-projects-com-au-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.59
  coverage:
    artifact_dirs: 33
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 6.3
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Energy Projects AU Authentication
  slug: energy-projects-com-au-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Energy Projects AU Domain Security
  slug: energy-projects-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: assess-commercial-solar-site
  slug: energy-projects-com-au-assess-commercial-solar-site
  url: https://artifacts.apis.io/energy-projects-com-au/skills/energy-projects-com-au-assess-commercial-solar-site.md
- name: get-agent-api-health
  slug: energy-projects-com-au-get-agent-api-health
  url: https://artifacts.apis.io/energy-projects-com-au/skills/energy-projects-com-au-get-agent-api-health.md
slug: energy-projects-com-au
tags:
- Solar
- Energy
- Commercial
- Australia
- Renewables
website: https://energy-projects.com.au/
---
