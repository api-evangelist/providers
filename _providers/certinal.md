---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://esign-staging.certinal.com
  baseurl_source: declared
  description: The Auth API from Certinal — 1 operation(s) for auth.
  name: Certinal Auth API
  slug: certinal-auth-api
- baseURL: https://esign-staging.certinal.com
  baseurl_source: declared
  description: The Rssp API from Certinal — 1 operation(s) for rssp.
  name: Certinal Rssp API
  slug: certinal-rssp-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/certinal/vendors/certinal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/certinal-vendors.yml
- group: design
  href: https://artifacts.apis.io/certinal/rules/certinal-rules.yml
  title: ''
  type: Spectral
  url: rules/certinal-rules.yml
- group: design
  href: https://artifacts.apis.io/certinal/json-ld/certinal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/certinal-context.jsonld
- group: design
  href: https://artifacts.apis.io/certinal/vocabulary/certinal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/certinal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/certinal/data-model/certinal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/certinal-data-model.yml
- group: auth
  href: https://artifacts.apis.io/certinal/authentication/certinal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/certinal-authentication.yml
- group: design
  href: https://artifacts.apis.io/certinal/conformance/certinal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/certinal-conformance.yml
- group: other
  href: https://artifacts.apis.io/certinal/hosts/certinal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/certinal-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.certinal.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.certinal.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.certinal.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.certinal.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://certinal.stoplight.io/docs/api/72b66de24898e-introduction
- group: company
  title: ''
  type: Blog
  url: https://www.certinal.com/blog
- group: auth
  href: https://artifacts.apis.io/certinal/security/certinal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certinal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://certinal.com/
- group: commercial
  href: https://artifacts.apis.io/certinal/terms/certinal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/certinal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/certinal/privacy/certinal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/certinal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/certinal/eligibility/certinal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/certinal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/certinal/ai-preferences/certinal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/certinal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/certinal/data-license/certinal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/certinal-data-license.yml
coverage:
  checked: '2026-10-16'
  detail: Certinal documentation is rendered via JavaScript with no machine‑readable spec discovered.
  evidence:
  - status: 404
    url: https://certinal.stoplight.io/docs/api/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-16'
description: Certinal provides a Healthcare Consent & Compliance Platform that digitizes consent capture, electronic signatures, and patient intake, integrating directly with EHR systems such as Epic, Cerner, MEDITECH, and OpenEMR. The platform is designed for healthcare organizations to meet regulatory requirements including HIPAA, 21 CFR Part 11, CMS‑0053‑F, DPDP, and PDPA, and to automate consent workflows across surgical, clinical trial, telehealth, and general treatment contexts.
json_schemas:
- name: PutAuthV1UsersUseridRequest
  property_count: 10
  slug: certinal-put-auth-v1-users-userid-request
- name: PutAuthV1UsersUseridResponse
  property_count: 2
  slug: certinal-put-auth-v1-users-userid-response
jsonld:
- class_count: 2
  name: Certinal Context
  property_count: 10
  slug: certinal-context
layout: provider
modified: '2026-10-16'
name: Certinal
nav: Providers
network: true
overview: 'Certinal is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Auth API and Rssp API. Tagged areas include Healthcare, Consent, Compliance, E-Signature, and EHR Integration.


  The Certinal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Certinal''s developer surface includes authentication, pricing, documentation, engineering blog, and 17 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Certinal API Rules
  rule_count: 12
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 0
  slug: certinal-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.87
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 19.7
    contract_quality: 27.0
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 28.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/certinal/certinal-2026-11-03T123731.png
security:
- kind: authentication
  name: Certinal Authentication
  slug: certinal-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Certinal Domain Security
  slug: certinal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: certinal
tags:
- Healthcare
- Consent
- Compliance
- E-Signature
- EHR Integration
- Regulatory
website: https://certinal.com/
---
