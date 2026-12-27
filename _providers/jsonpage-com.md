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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Company data API providing SIREN, SIRET, VAT, IBAN, KYB, EORI checks and monitoring across 14 European countries.
  name: Jsonpage API
  slug: jsonpage-api
- baseURL: https://api.jsonpage.com/v2
  baseurl_source: declared
  description: Company data API. It serves 14 countries (FR, BE, CH, GB, NO, FI, LV, IE, SE, EE, LT, AU, SG, JP) with one format, completes and checks form input (/v2/autocomplete, /v2/validate), verifies EORI custo
  name: Jsonpage API API
  slug: jsonpage-api-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/jsonpage-com/plans/jsonpage-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jsonpage-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jsonpage-com/rules/jsonpage-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jsonpage-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jsonpage-com/json-ld/jsonpage-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jsonpage-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jsonpage-com/vocabulary/jsonpage-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jsonpage-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jsonpage-com/data-model/jsonpage-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jsonpage-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/jsonpage-com/security/jsonpage-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jsonpage-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jsonpage-com/authentication/jsonpage-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jsonpage-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/jsonpage-com/errors/jsonpage-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jsonpage-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jsonpage-com/conformance/jsonpage-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jsonpage-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jsonpage-com/llms/jsonpage-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jsonpage-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/jsonpage-com/well-known/jsonpage-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jsonpage-com-security.txt
- group: agent
  href: https://artifacts.apis.io/jsonpage-com/well-known/jsonpage-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jsonpage-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jsonpage-com/hosts/jsonpage-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jsonpage-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jsonpage.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jsonpage.com/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://jsonpage.com/en/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jsonpage
- group: auth
  href: https://artifacts.apis.io/jsonpage-com/security/jsonpage-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jsonpage-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jsonpage-com/security/jsonpage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jsonpage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jsonpage.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://jsonpage.com/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://jsonpage.com/en/pricing
created: '2026-12-02'
description: Jsonpage provides APIs to verify company information across 14 European countries, offering endpoints for SIREN, SIRET, VAT number, IBAN, KYB, EORI checks and company monitoring. The service targets accounting firms, e‑commerce platforms and invoicing software, delivering up‑to‑date company records, tax identifiers and compliance data via a REST API. It includes pricing details, integration guides for WooCommerce, Shopify, PrestaShop and automation tools, and offers a free tier for trial access.
image: https://jsonpage.com/assets/og-image.png
json_schemas:
- name: EORICheck
  property_count: 9
  slug: jsonpage-com-eoricheck
- name: IBANCheck
  property_count: 11
  slug: jsonpage-com-ibancheck
- name: KYBReport
  property_count: 5
  slug: jsonpage-com-kybreport
- name: Suggestion
  property_count: 6
  slug: jsonpage-com-suggestion
- name: V2Company
  property_count: 27
  slug: jsonpage-com-v2-company
- name: Validation
  property_count: 4
  slug: jsonpage-com-validation
jsonld:
- class_count: 48
  name: Jsonpage Com Context
  property_count: 146
  slug: jsonpage-com-context
layout: provider
modified: '2026-12-02'
name: Jsonpage
nav: Providers
network: true
overview: 'Jsonpage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Finance, Data, and Verification.


  The Jsonpage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jsonpage''s developer surface includes authentication, documentation, pricing, and 19 more developer resources.'
plans:
- name: Jsonpage Plans Pricing
  plan_count: 4
  slug: jsonpage-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Jsonpage API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 3
  slug: jsonpage-com-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 43.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/jsonpage-com/jsonpage-com-2026-12-08T222041.png
security:
- kind: authentication
  name: Jsonpage Authentication
  slug: jsonpage-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Jsonpage Domain Security
  slug: jsonpage-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jsonpage Vulnerability Disclosure
  slug: jsonpage-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jsonpage-com
tags:
- Company
- Finance
- Data
- Verification
website: https://jsonpage.com/en/
---
