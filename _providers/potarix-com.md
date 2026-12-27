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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Potarix Agentic Access
  operation_count: 21
  slug: potarix-com-agentic-access
  summary_line: 21 operations · 9 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.potarix.com/enricher
  baseurl_source: declared
  description: Profile, credit balance, and API-key self-service.
  name: Potarix Account API
  slug: potarix-com-account-api
- baseURL: https://enricher.potarix.com
  baseurl_source: declared
  description: The Admin API from Potarix — 2 operation(s) for admin.
  name: Potarix Admin API
  slug: potarix-com-admin-api
- baseURL: https://api.potarix.com/enricher
  baseurl_source: declared
  description: Credit purchase and off-session top-up.
  name: Potarix Billing API
  slug: potarix-com-billing-api
- baseURL: https://enricher.potarix.com
  baseurl_source: declared
  description: The Enrich API from Potarix — 2 operation(s) for enrich.
  name: Potarix Enrich API
  slug: potarix-com-enrich-api
- baseURL: https://api.potarix.com/enricher
  baseurl_source: declared
  description: The billable data-lookup endpoints.
  name: Potarix Enrichment API
  slug: potarix-com-enrichment-api
- baseURL: https://enricher.potarix.com
  baseurl_source: declared
  description: The Health API from Potarix — 1 operation(s) for health.
  name: Potarix Health API
  slug: potarix-com-health-api
- baseURL: https://enricher.potarix.com
  baseurl_source: declared
  description: The ledger API from Potarix — 1 operation(s) for ledger.
  name: Potarix Ledger API
  slug: potarix-com-ledger-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/potarix-com/capabilities/potarix-com-capability-edges.yml
  title: Potarix Business Capability Map
  type: CapabilityMap
  url: capabilities/potarix-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/potarix-com/agentic-access/potarix-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/potarix-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/potarix-com/rules/potarix-com-rules.yml
  title: ''
  type: Spectral
  url: rules/potarix-com-rules.yml
- group: design
  href: https://artifacts.apis.io/potarix-com/json-ld/potarix-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/potarix-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/potarix-com/vocabulary/potarix-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/potarix-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/potarix-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/potarix-com/data-model/potarix-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/potarix-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/potarix-com/conventions/potarix-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/potarix-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/potarix-com/conventions/potarix-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/potarix-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/potarix-com/errors/potarix-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/potarix-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/potarix-com/conformance/potarix-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/potarix-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/potarix-com/llms/potarix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/potarix-com-llms.txt
- group: other
  href: https://artifacts.apis.io/potarix-com/a2a/potarix-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/potarix-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/potarix-com/well-known/potarix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/potarix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/potarix-com/hosts/potarix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/potarix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/potarix-com/vendors/potarix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/potarix-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/potarix-com/scopes/potarix-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/potarix-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/potarix-com/authentication/potarix-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/potarix-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/potarix-com/security/potarix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/potarix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.potarix.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.potarix.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.potarix.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.potarix.com/terms
created: '2026-11-21'
description: Potarix is a research platform that surfaces newly formed and funded companies, providing weekly intelligence on startups, their funding rounds, and key metrics. The service aggregates data from multiple sources, enriches company profiles with founder information, contact details, and social media links, and delivers curated results via email. Potarix aims to help sales, investment, and business development teams identify and engage with emerging companies efficiently.
image: https://potarix.com/Potarix1200x630.png
json_schemas:
- name: CompanyEnrichRequest
  property_count: 8
  slug: potarix-com-company-enrich-request
- name: CompanyEnrichResponse
  property_count: 3
  slug: potarix-com-company-enrich-response
- name: CreateApiKeyRequest
  property_count: 2
  slug: potarix-com-create-api-key-request
- name: CreateApiKeyResponse
  property_count: 4
  slug: potarix-com-create-api-key-response
- name: FindAllRequest
  property_count: 4
  slug: potarix-com-find-all-request
- name: FindAllResponse
  property_count: 12
  slug: potarix-com-find-all-response
- name: FindEmailCompanyResponse
  property_count: 7
  slug: potarix-com-find-email-company-response
- name: FindEmailPersonRequest
  property_count: 5
  slug: potarix-com-find-email-person-request
- name: FindWebsiteRequest
  property_count: 2
  slug: potarix-com-find-website-request
- name: FindWebsiteResponse
  property_count: 6
  slug: potarix-com-find-website-response
- name: RevokeApiKeyRequest
  property_count: 1
  slug: potarix-com-revoke-api-key-request
jsonld:
- class_count: 34
  name: Potarix Com Context
  property_count: 69
  slug: potarix-com-context
layout: provider
modified: '2026-11-21'
name: Potarix
nav: Providers
network: true
overview: 'Potarix publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Admin API, Billing API, and 4 more. Tagged areas include Company, Data, Startups, Funding, and Research.


  The Potarix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Potarix''s developer surface includes authentication, pricing, and 21 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Potarix API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 7
  slug: potarix-com-rules
scopes:
- name: Potarix Scopes
  scope_count: 3
  slug: potarix-com-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.46
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 42.9
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Potarix Authentication
  slug: potarix-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Potarix Domain Security
  slug: potarix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: potarix-enricher
  slug: potarix-com-enricher
  url: https://artifacts.apis.io/potarix-com/skills/potarix-com-enricher.md
slug: potarix-com
tags:
- Company
- Data
- Startups
- Funding
- Research
website: https://www.potarix.com/
---
