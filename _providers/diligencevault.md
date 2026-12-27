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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DiligenceVault Agentic Access
  operation_count: 3
  slug: diligencevault-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: http://dev-dv-portal.azurewebsites.net/publicapi_service/api/v1
  baseurl_source: declared
  description: List of Firms
  name: DiligenceVault Firms API
  slug: diligencevault-firms-api
- baseURL: http://dev-dv-portal.azurewebsites.net/publicapi_service/api/v1
  baseurl_source: declared
  description: The Get Token API from DiligenceVault — 1 operation(s) for get token.
  name: DiligenceVault Get Token API
  slug: diligencevault-get-token-api
- baseURL: http://dev-dv-portal.azurewebsites.net/publicapi_service/api/v1
  baseurl_source: declared
  description: The Products Download API from DiligenceVault — 1 operation(s) for products download.
  name: DiligenceVault Products Download API
  slug: diligencevault-products-download-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/diligencevault/agentic-access/diligencevault-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/diligencevault-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/diligencevault/rules/diligencevault-rules.yml
  title: ''
  type: Spectral
  url: rules/diligencevault-rules.yml
- group: design
  href: https://artifacts.apis.io/diligencevault/json-ld/diligencevault-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/diligencevault-context.jsonld
- group: design
  href: https://artifacts.apis.io/diligencevault/vocabulary/diligencevault-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/diligencevault-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/diligencevault/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/diligencevault/data-model/diligencevault-data-model.yml
  title: ''
  type: DataModel
  url: data-model/diligencevault-data-model.yml
- group: design
  href: https://artifacts.apis.io/diligencevault/errors/diligencevault-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/diligencevault-problem-types.yml
- group: design
  href: https://artifacts.apis.io/diligencevault/conformance/diligencevault-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diligencevault-conformance.yml
- group: agent
  href: https://artifacts.apis.io/diligencevault/llms/diligencevault-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diligencevault-llms.txt
- group: other
  href: https://artifacts.apis.io/diligencevault/hosts/diligencevault-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diligencevault-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://diligencevault.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://diligencevault.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://diligencevault.com/pricing/
- group: auth
  href: https://artifacts.apis.io/diligencevault/authentication/diligencevault-authentication.yml
  title: ''
  type: Authentication
  url: authentication/diligencevault-authentication.yml
- group: auth
  href: https://artifacts.apis.io/diligencevault/security/diligencevault-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/diligencevault-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/diligencevault/security/diligencevault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diligencevault-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://diligencevault.com/
created: '2026-11-30'
description: DiligenceVault provides a cloud‑based platform that streamlines due‑diligence, data collection, and analysis for asset allocators, asset managers, and network intelligence professionals. The solution integrates AI‑driven insights, customizable questionnaires, and secure data sharing to help investment firms accelerate onboarding, compliance, and ongoing monitoring of private market investments. With a focus on security, privacy, and regulatory compliance, DiligenceVault enables firms to build robust due‑diligence workflows and collaborate across teams and external partners.
image: https://diligencevault.com/wp-content/uploads/2026/04/DiligenceVault-Website-Social-Image.jpg
json_schemas:
- name: Firms
  property_count: 9
  slug: diligencevault-firms
- name: GetToken
  property_count: 1
  slug: diligencevault-get-token
jsonld:
- class_count: 4
  name: Diligencevault Context
  property_count: 14
  slug: diligencevault-context
layout: provider
modified: '2026-11-30'
name: DiligenceVault
nav: Providers
network: true
overview: 'DiligenceVault publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Firms API, Get Token API, and Products Download API. Tagged areas include Company, Fintech, Due Diligence, Investment, and Artificial Intelligence.


  The DiligenceVault catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DiligenceVault''s developer surface includes pricing, authentication, and 15 more developer resources.'
plans:
- name: DiligenceVault Plans Pricing
  plan_count: 0
  slug: diligencevault-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: DiligenceVault API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: diligencevault-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 34.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.6
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: DiligenceVault Authentication
  slug: diligencevault-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: DiligenceVault Domain Security
  slug: diligencevault-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: DiligenceVault Trust Center
  slug: diligencevault-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: get-firms
  slug: diligencevault-get-firms-skill
  url: https://artifacts.apis.io/diligencevault/skills/diligencevault-get-firms-skill.md
slug: diligencevault
tags:
- Company
- Fintech
- Due Diligence
- Investment
- Artificial Intelligence
website: https://diligencevault.com/
---
