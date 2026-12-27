---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: IBAN Checker Agentic Access
  operation_count: 5
  slug: ibanchecker-cash-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 2
apis:
- baseURL: https://ibanchecker.cash/api/v1
  baseurl_source: declared
  description: The Extract API from IBAN Checker — 1 operation(s) for extract.
  name: IBAN Checker Extract API
  slug: ibanchecker-cash-extract-api
- baseURL: https://ibanchecker.cash/api/v1
  baseurl_source: declared
  description: The Formats API from IBAN Checker — 1 operation(s) for formats.
  name: IBAN Checker Formats API
  slug: ibanchecker-cash-formats-api
- baseURL: https://ibanchecker.cash/api/v1
  baseurl_source: declared
  description: The Swift API from IBAN Checker — 1 operation(s) for swift.
  name: IBAN Checker Swift API
  slug: ibanchecker-cash-swift-api
- baseURL: https://ibanchecker.cash/api/v1
  baseurl_source: declared
  description: The Validate API from IBAN Checker — 2 operation(s) for validate.
  name: IBAN Checker Validate API
  slug: ibanchecker-cash-validate-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/ibanchecker-cash/agentic-access/ibanchecker-cash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ibanchecker-cash-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ibanchecker-cash/plans/ibanchecker-cash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ibanchecker-cash-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ibanchecker-cash/rules/ibanchecker-cash-rules.yml
  title: ''
  type: Spectral
  url: rules/ibanchecker-cash-rules.yml
- group: design
  href: https://artifacts.apis.io/ibanchecker-cash/json-ld/ibanchecker-cash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ibanchecker-cash-context.jsonld
- group: design
  href: https://artifacts.apis.io/ibanchecker-cash/vocabulary/ibanchecker-cash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ibanchecker-cash-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ibanchecker-cash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ibanchecker-cash/data-model/ibanchecker-cash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ibanchecker-cash-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ibanchecker-cash/changelog/ibanchecker-cash-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ibanchecker-cash-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ibanchecker.cash/security
- group: design
  href: https://artifacts.apis.io/ibanchecker-cash/errors/ibanchecker-cash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ibanchecker-cash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ibanchecker-cash/conformance/ibanchecker-cash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ibanchecker-cash-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ibanchecker-cash/llms/ibanchecker-cash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ibanchecker-cash-llms.txt
- group: auth
  href: https://artifacts.apis.io/ibanchecker-cash/well-known/ibanchecker-cash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ibanchecker-cash-security.txt
- group: agent
  href: https://artifacts.apis.io/ibanchecker-cash/well-known/ibanchecker-cash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ibanchecker-cash-well-known.yml
- group: other
  href: https://artifacts.apis.io/ibanchecker-cash/hosts/ibanchecker-cash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ibanchecker-cash-hosts.yml
- group: other
  href: https://artifacts.apis.io/ibanchecker-cash/vendors/ibanchecker-cash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ibanchecker-cash-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ibanchecker.cash/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://ibanchecker.cash/status
- group: auth
  title: ''
  type: Security
  url: https://ibanchecker.cash/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ibanchecker.cash/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ibanchecker.cash/pricing
- group: start
  title: ''
  type: Login
  url: https://ibanchecker.cash/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://ibanchecker.cash/changelog
- group: company
  title: ''
  type: Blog
  url: https://ibanchecker.cash/blog
- group: docs
  title: ''
  type: APIReference
  url: https://ibanchecker.cash/llms.txt
- group: auth
  href: https://artifacts.apis.io/ibanchecker-cash/authentication/ibanchecker-cash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ibanchecker-cash-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ibanchecker-cash/security/ibanchecker-cash-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ibanchecker-cash-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ibanchecker-cash/security/ibanchecker-cash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ibanchecker-cash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ibanchecker-cash/security/ibanchecker-cash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ibanchecker-cash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ibanchecker.cash/
created: '2026-11-11'
description: IBAN Checker provides a free online tool to validate International Bank Account Numbers (IBANs) across 92 countries. It offers instant verification of bank name, BIC code, and format breakdown without storing any data, serving finance teams and developers needing quick IBAN checks. The service is hosted at ibanchecker.cash and includes comprehensive documentation and API access for integration.
image: https://ibanchecker.cash/opengraph-image-12o0cb.png?69f3055c4d66bf64
json_schemas:
- name: ValidationResult
  property_count: 22
  slug: ibanchecker-cash-validation-result
jsonld:
- class_count: 2
  name: Ibanchecker Cash Context
  property_count: 25
  slug: ibanchecker-cash-context
layout: provider
modified: '2026-11-11'
name: IBAN Checker
nav: Providers
network: true
overview: 'IBAN Checker publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Extract API, Formats API, Swift API, and 1 more. Tagged areas include Company, Finance, Banking, and Validation.


  The IBAN Checker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IBAN Checker''s developer surface includes changelog, pricing, engineering blog, API reference, authentication, and 25 more developer resources.'
plans:
- name: IBAN Checker Plans Pricing
  plan_count: 5
  slug: ibanchecker-cash-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: IBAN Checker API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: ibanchecker-cash-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.4
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.96
  coverage:
    artifact_dirs: 26
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 72.9
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ibanchecker-cash/ibanchecker-cash-2026-12-08T215737.png
security:
- kind: authentication
  name: IBAN Checker Authentication
  slug: ibanchecker-cash-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: IBAN Checker Domain Security
  slug: ibanchecker-cash-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: IBAN Checker Vulnerability Disclosure
  slug: ibanchecker-cash-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: IBAN Checker Trust Center
  slug: ibanchecker-cash-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, PCI DSS
skill_count: 1
skills:
- name: validate-iban
  slug: ibanchecker-cash-validate-iban
  url: https://artifacts.apis.io/ibanchecker-cash/skills/ibanchecker-cash-validate-iban.md
slug: ibanchecker-cash
tags:
- Company
- Finance
- Banking
- Validation
website: https://ibanchecker.cash/
---
