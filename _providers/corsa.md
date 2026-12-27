---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.corsa.finance
  baseurl_source: declared
  description: Corsa API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Corsa API
  slug: corsa-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/corsa/vendors/corsa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corsa-vendors.yml
- group: operate
  href: https://artifacts.apis.io/corsa/rate-limits/corsa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corsa-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/corsa/rules/corsa-rules.yml
  title: ''
  type: Spectral
  url: rules/corsa-rules.yml
- group: design
  href: https://artifacts.apis.io/corsa/json-ld/corsa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corsa-context.jsonld
- group: design
  href: https://artifacts.apis.io/corsa/vocabulary/corsa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corsa-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/corsa/data-model/corsa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corsa-data-model.yml
- group: auth
  href: https://artifacts.apis.io/corsa/authentication/corsa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corsa-authentication.yml
- group: design
  href: https://artifacts.apis.io/corsa/conformance/corsa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corsa-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corsa/llms/corsa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corsa-llms.txt
- group: other
  href: https://artifacts.apis.io/corsa/a2a/corsa-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/corsa-a2a.yml
- group: auth
  href: https://artifacts.apis.io/corsa/well-known/corsa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corsa-security.txt
- group: agent
  href: https://artifacts.apis.io/corsa/well-known/corsa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corsa-well-known.yml
- group: other
  href: https://artifacts.apis.io/corsa/hosts/corsa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corsa-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corsa.finance/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.corsa.finance
- group: auth
  title: ''
  type: Security
  url: https://corsa.finance/security/hyok
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corsa.finance/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corsa-labs
- group: company
  title: ''
  type: Blog
  url: https://corsa.finance/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.corsa.finance/developer-quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corsa.finance/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.corsa.finance`
- group: auth
  href: https://artifacts.apis.io/corsa/security/corsa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/corsa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/corsa/security/corsa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corsa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corsa/security/corsa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corsa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corsa.finance/
created: '2026-12-14'
description: Corsa is the AI‑native compliance and risk operating system for banks, financial institutions and fintechs. It unifies transaction monitoring, case management, dynamic risk assessment, a compliance CRM and AI agents into a single platform, helping institutions meet AML, KYC and regulatory requirements with modern automation and intelligent insights.
image: https://framerusercontent.com/images/nOEor3LuUIHuzXqHcKistJKm6s.png
json_schemas:
- name: GetV1MembersIndividualsMemberidResponse
  property_count: 9
  slug: corsa-get-v1-members-individuals-memberid-response
- name: PatchV1ClientsIndividualsBulkUpdateRequest
  property_count: 5
  slug: corsa-patch-v1-clients-individuals-bulk-update-request
- name: PostV1ClientsCorporatesRequest
  property_count: 15
  slug: corsa-post-v1-clients-corporates-request
- name: PostV1MembersCorporatesRequest
  property_count: 22
  slug: corsa-post-v1-members-corporates-request
- name: PostV1MembersIndividualsMemberidDocumentsRequest
  property_count: 5
  slug: corsa-post-v1-members-individuals-memberid-documents-request
- name: PostV1MembersIndividualsRequest
  property_count: 25
  slug: corsa-post-v1-members-individuals-request
jsonld:
- class_count: 19
  name: Corsa Context
  property_count: 73
  slug: corsa-context
layout: provider
modified: '2026-12-14'
name: Corsa
nav: Providers
network: true
overview: 'Corsa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Compliance, AML, and Risk Management.


  The Corsa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Corsa''s developer surface includes authentication, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 1
  name: Corsa Rate Limits
  slug: corsa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Corsa API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 3
  slug: corsa-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.36
      facet: regulatory
      mean: 15.1
      score: 37.5
      weight: 0.15
    base: 39.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.96
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 47.6
  previous_composite: 43.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Corsa Authentication
  slug: corsa-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Corsa Domain Security
  slug: corsa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Corsa Vulnerability Disclosure
  slug: corsa-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Corsa Trust Center
  slug: corsa-trust-center
  summary_line: trust center published
slug: corsa
tags:
- Company
- Fintech
- Compliance
- AML
- Risk Management
website: https://corsa.finance/
---
