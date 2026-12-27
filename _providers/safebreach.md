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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://companyName.safebreach.com
  baseurl_source: declared
  description: Safebreach API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Safebreach API
  slug: safebreach-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/safebreach/rules/safebreach-rules.yml
  title: ''
  type: Spectral
  url: rules/safebreach-rules.yml
- group: design
  href: https://artifacts.apis.io/safebreach/json-ld/safebreach-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/safebreach-context.jsonld
- group: design
  href: https://artifacts.apis.io/safebreach/vocabulary/safebreach-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/safebreach-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/safebreach/data-model/safebreach-data-model.yml
  title: ''
  type: DataModel
  url: data-model/safebreach-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.safebreach.com/
- group: auth
  href: https://artifacts.apis.io/safebreach/authentication/safebreach-authentication.yml
  title: ''
  type: Authentication
  url: authentication/safebreach-authentication.yml
- group: design
  href: https://artifacts.apis.io/safebreach/conformance/safebreach-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safebreach-conformance.yml
- group: agent
  href: https://artifacts.apis.io/safebreach/llms/safebreach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safebreach-llms.txt
- group: agent
  href: https://artifacts.apis.io/safebreach/well-known/safebreach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safebreach-well-known.yml
- group: other
  href: https://artifacts.apis.io/safebreach/hosts/safebreach-hosts.yml
  title: ''
  type: Hosts
  url: hosts/safebreach-hosts.yml
- group: other
  href: https://artifacts.apis.io/safebreach/vendors/safebreach-vendors.yml
  title: ''
  type: Vendors
  url: vendors/safebreach-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.safebreach.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.safebreach.com/s/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.safebreach.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.safebreach.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.safebreach.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.safebreach.com/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SafeBreach-Labs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.safebreach.com/
- group: company
  title: ''
  type: Blog
  url: https://www.safebreach.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.safebreach.com/getting-started
- group: auth
  href: https://artifacts.apis.io/safebreach/security/safebreach-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/safebreach-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/safebreach/security/safebreach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safebreach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://safebreach.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.safebreach.com/
created: '2026-12-17'
description: SafeBreach provides an AI‑driven Continuous Threat Exposure Management (CTEM) platform that helps enterprises simulate attacks, validate security controls, and prioritize remediation. Leveraging real‑world threat intelligence and automated breach simulations, the solution integrates with SOAR, ticketing, and workflow tools to deliver actionable guidance across finance, healthcare, life‑sciences, and IT/OT environments. Over a decade of experience supports Fortune 500 customers in protecting critical assets and improving security posture.
image: https://www.safebreach.com/wp-content/uploads/2026/11/phase_4_validation-1.png
json_schemas:
- name: GetApiDataV1AccountsAccountidDetailedtestsummariesResponse
  property_count: 4
  slug: safebreach-get-api-data-v1-accounts-accountid-detailedtestsummaries-response
- name: GetApiDataV1AccountsAccountidTestsummariesPlanrunidResponse
  property_count: 10
  slug: safebreach-get-api-data-v1-accounts-accountid-testsummaries-planrunid-response
- name: GetApiDataV1AccountsAccountidTestsummariesResponse
  property_count: 8
  slug: safebreach-get-api-data-v1-accounts-accountid-testsummaries-response
- name: PostApiConfigV2AccountsAccountidPlansRequest
  property_count: 6
  slug: safebreach-post-api-config-v2-accounts-accountid-plans-request
- name: PostApiContentV1AccountsAccountidCustommethodsRequest
  property_count: 7
  slug: safebreach-post-api-content-v1-accounts-accountid-custommethods-request
- name: PutApiContentV1AccountsAccountidCustommethodsIdRequest
  property_count: 4
  slug: safebreach-put-api-content-v1-accounts-accountid-custommethods-id-request
jsonld:
- class_count: 9
  name: Safebreach Context
  property_count: 26
  slug: safebreach-context
layout: provider
modified: '2026-12-17'
name: Safebreach
nav: Providers
network: true
overview: 'Safebreach is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Threat Management, Artificial Intelligence, and Enterprise.


  The Safebreach catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Safebreach''s developer surface includes authentication, support, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Safebreach API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: safebreach-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 35.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 76.8
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Safebreach Authentication
  slug: safebreach-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Safebreach Domain Security
  slug: safebreach-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Safebreach Trust Center
  slug: safebreach-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR, CSA STAR
slug: safebreach
tags:
- Company
- Security
- Threat Management
- Artificial Intelligence
- Enterprise
website: https://safebreach.com
---
