---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: SONAR KYB Agentic Access
  operation_count: 18
  slug: getsonar-report-agentic-access
  summary_line: 18 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.getsonar.report
  baseurl_source: declared
  description: The agents API from SONAR KYB, for agents.
  name: SONAR KYB Agents API
  slug: getsonar-report-agents-api
- baseURL: https://api.getsonar.report
  baseurl_source: declared
  description: The auth API from SONAR KYB, for auth.
  name: SONAR KYB Auth API
  slug: getsonar-report-auth-api
- baseURL: https://api.getsonar.report
  baseurl_source: declared
  description: The companies API from SONAR KYB, for companies.
  name: SONAR KYB Companies API
  slug: getsonar-report-companies-api
- baseURL: https://api.getsonar.report
  baseurl_source: declared
  description: The meta API from SONAR KYB, for meta.
  name: SONAR KYB Meta API
  slug: getsonar-report-meta-api
- baseURL: https://api.getsonar.report
  baseurl_source: declared
  description: The usage API from SONAR KYB, for usage.
  name: SONAR KYB Usage API
  slug: getsonar-report-usage-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/getsonar-report/agentic-access/getsonar-report-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getsonar-report-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getsonar-report/rate-limits/getsonar-report-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getsonar-report-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getsonar-report/plans/getsonar-report-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getsonar-report-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getsonar-report/rules/getsonar-report-rules.yml
  title: ''
  type: Spectral
  url: rules/getsonar-report-rules.yml
- group: design
  href: https://artifacts.apis.io/getsonar-report/json-ld/getsonar-report-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getsonar-report-context.jsonld
- group: design
  href: https://artifacts.apis.io/getsonar-report/vocabulary/getsonar-report-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getsonar-report-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getsonar-report/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getsonar-report/data-model/getsonar-report-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getsonar-report-data-model.yml
- group: design
  href: https://artifacts.apis.io/getsonar-report/conventions/getsonar-report-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getsonar-report-conventions.yml
- group: design
  href: https://artifacts.apis.io/getsonar-report/conventions/getsonar-report-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getsonar-report-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getsonar.report/security
- group: auth
  href: https://artifacts.apis.io/getsonar-report/authentication/getsonar-report-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getsonar-report-authentication.yml
- group: design
  href: https://artifacts.apis.io/getsonar-report/errors/getsonar-report-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getsonar-report-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getsonar-report/conformance/getsonar-report-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getsonar-report-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getsonar-report/llms/getsonar-report-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsonar-report-llms.txt
- group: auth
  href: https://artifacts.apis.io/getsonar-report/well-known/getsonar-report-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getsonar-report-security.txt
- group: agent
  href: https://artifacts.apis.io/getsonar-report/well-known/getsonar-report-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsonar-report-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsonar-report/hosts/getsonar-report-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsonar-report-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsonar-report/vendors/getsonar-report-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsonar-report-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://getsonar.report/security
- group: company
  title: ''
  type: Newsroom
  url: https://getsonar.report/news
- group: start
  title: ''
  type: Login
  url: https://getsonar.report/login
- group: start
  title: ''
  type: GettingStarted
  url: https://getsonar.report/guides/kyb-checklist-vendor-onboarding
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.getsonar.report&quot;
- group: auth
  href: https://artifacts.apis.io/getsonar-report/security/getsonar-report-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getsonar-report-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getsonar-report/security/getsonar-report-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getsonar-report-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getsonar-report/security/getsonar-report-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsonar-report-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsonar.report/
- group: docs
  title: ''
  type: Documentation
  url: https://api.getsonar.report/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://getsonar.report/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsonar.report/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsonar.report/privacy
created: '2026-12-12'
description: SONAR KYB provides KYB due‑diligence data on vendors, partners and resellers by querying public company registers across 30 countries. It returns registry records, owners, sanctions lists, PEP and adverse media information within minutes, and supplies a receipt for each source. The service offers one free report per user and charges €0.01 per additional company lookup, with volume pricing for teams. Built by UF Insula Ltd in England and Wales, SONAR KYB aims to help compliance teams outside AML regulation quickly verify business partners.
image: https://getsonar.report/og-default.png
json_schemas:
- name: CompanyLookupRequest
  property_count: 5
  slug: getsonar-report-company-lookup-request
- name: CompanyLookupResponse
  property_count: 15
  slug: getsonar-report-company-lookup-response
- name: FindingsRequest
  property_count: 6
  slug: getsonar-report-findings-request
- name: FindingsResponse
  property_count: 13
  slug: getsonar-report-findings-response
- name: OfficersResponse
  property_count: 13
  slug: getsonar-report-officers-response
- name: RunRequest
  property_count: 7
  slug: getsonar-report-run-request
jsonld:
- class_count: 34
  name: Getsonar Report Context
  property_count: 118
  slug: getsonar-report-context
layout: provider
modified: '2026-12-12'
name: SONAR KYB
nav: Providers
network: true
overview: 'SONAR KYB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Auth API, Companies API, and 2 more. Tagged areas include Company, KYB, Compliance, and Due Diligence.


  The SONAR KYB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SONAR KYB''s developer surface includes authentication, getting-started guide, documentation, pricing, and 28 more developer resources.'
plans:
- name: SONAR KYB Plans Pricing
  plan_count: 4
  slug: getsonar-report-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: SONAR KYB Rate Limits
  slug: getsonar-report-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: SONAR KYB API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 3
  slug: getsonar-report-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.5
  coverage:
    artifact_dirs: 23
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 43.6
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SONAR KYB Authentication
  slug: getsonar-report-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SONAR KYB Domain Security
  slug: getsonar-report-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SONAR KYB Vulnerability Disclosure
  slug: getsonar-report-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SONAR KYB Trust Center
  slug: getsonar-report-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: getsonar-report-auth-key-management
  slug: getsonar-report-auth-key-management
  url: https://artifacts.apis.io/getsonar-report/skills/getsonar-report-auth-key-management.md
- name: getsonar-report-company-lookup
  slug: getsonar-report-company-lookup
  url: https://artifacts.apis.io/getsonar-report/skills/getsonar-report-company-lookup.md
- name: getsonar-report-create-run-and-share
  slug: getsonar-report-create-run-and-share
  url: https://artifacts.apis.io/getsonar-report/skills/getsonar-report-create-run-and-share.md
slug: getsonar-report
tags:
- Company
- KYB
- Compliance
- Due Diligence
website: https://getsonar.report/
---
