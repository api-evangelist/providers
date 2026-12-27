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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Inforcer Agentic Access
  operation_count: 21
  slug: inforcer-agentic-access
  summary_line: 21 operations · 2 acting
api_count: 1
apis:
- baseURL: http://localhost:7072/api
  baseurl_source: declared
  description: Endpoints for managing assessments
  name: Inforcer Assessments API
  slug: inforcer-assessments-api
- baseURL: http://localhost:7072/api
  baseurl_source: declared
  description: Endpoints for viewing activity log events in the system
  name: Inforcer Audit API
  slug: inforcer-audit-api
- baseURL: http://localhost:7072/api
  baseurl_source: declared
  description: Endpoints for triggering and managing reports
  name: Inforcer Reports API
  slug: inforcer-reports-api
- baseURL: http://localhost:7072/api
  baseurl_source: declared
  description: Endpoints for managing tenants in the system
  name: Inforcer Tenants API
  slug: inforcer-tenants-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/inforcer/agentic-access/inforcer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inforcer-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/inforcer/rules/inforcer-rules.yml
  title: ''
  type: Spectral
  url: rules/inforcer-rules.yml
- group: design
  href: https://artifacts.apis.io/inforcer/json-ld/inforcer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inforcer-context.jsonld
- group: design
  href: https://artifacts.apis.io/inforcer/vocabulary/inforcer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inforcer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inforcer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inforcer/data-model/inforcer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inforcer-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.inforcer.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.inforcer.com/
- group: design
  href: https://artifacts.apis.io/inforcer/errors/inforcer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inforcer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inforcer/conformance/inforcer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inforcer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inforcer/llms/inforcer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inforcer-llms.txt
- group: auth
  href: https://artifacts.apis.io/inforcer/well-known/inforcer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inforcer-security.txt
- group: auth
  href: https://artifacts.apis.io/inforcer/well-known/inforcer-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inforcer-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/inforcer/well-known/inforcer-discover-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inforcer-discover-security.txt
- group: agent
  href: https://artifacts.apis.io/inforcer/well-known/inforcer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inforcer-well-known.yml
- group: other
  href: https://artifacts.apis.io/inforcer/hosts/inforcer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inforcer-hosts.yml
- group: other
  href: https://artifacts.apis.io/inforcer/vendors/inforcer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inforcer-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inforcer.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inforcer.com/
- group: auth
  href: https://artifacts.apis.io/inforcer/authentication/inforcer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inforcer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inforcer/security/inforcer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inforcer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inforcer/security/inforcer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inforcer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inforcer/security/inforcer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inforcer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inforcer.com
created: '2026-12-04'
description: Inforcer is a multi‑tenant platform built for Managed Service Providers to sell, secure and support Microsoft 365 and Copilot at scale. Founded in the UK in 2023, the company now serves over 1,400 MSPs across 38 countries from offices in the UK, US, Europe and Australia. The platform combines Microsoft 365 management, policy automation, threat detection and AI‑enabled response, helping MSPs streamline onboarding, reduce engineering effort and improve security for their customers.
image: https://www.inforcer.com/hubfs/Website%20Social%20Share%20(2).jpg
json_schemas:
- name: getUserResponse
  property_count: 4
  slug: inforcer-get-user-response
- name: getUserSummariesResponse
  property_count: 6
  slug: inforcer-get-user-summaries-response
- name: searchAuditEventsRequest
  property_count: 6
  slug: inforcer-search-audit-events-request
- name: tenantComparisonResponse
  property_count: 4
  slug: inforcer-tenant-comparison-response
- name: tenantGroupsResponse
  property_count: 6
  slug: inforcer-tenant-groups-response
- name: triggerReportRequest
  property_count: 2
  slug: inforcer-trigger-report-request
jsonld:
- class_count: 57
  name: Inforcer Context
  property_count: 239
  slug: inforcer-context
layout: provider
modified: '2026-12-04'
name: Inforcer
nav: Providers
network: true
overview: 'Inforcer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Assessments API, Audit API, Reports API, and 1 more. Tagged areas include Company, MSP, Microsoft 365, Security, and Artificial Intelligence.


  The Inforcer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inforcer''s developer surface includes documentation, authentication, and 22 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Inforcer API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 6
  slug: inforcer-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.33
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inforcer/inforcer-2026-12-08T220523.png
security:
- kind: authentication
  name: Inforcer Authentication
  slug: inforcer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Inforcer Domain Security
  slug: inforcer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inforcer Vulnerability Disclosure
  slug: inforcer-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Inforcer Trust Center
  slug: inforcer-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: inforcer-assessments-run
  slug: inforcer-assessments-run
  url: https://artifacts.apis.io/inforcer/skills/inforcer-assessments-run.md
- name: inforcer-audit-search
  slug: inforcer-audit-search
  url: https://artifacts.apis.io/inforcer/skills/inforcer-audit-search.md
slug: inforcer
tags:
- Company
- MSP
- Microsoft 365
- Security
- Artificial Intelligence
website: https://www.inforcer.com
---
