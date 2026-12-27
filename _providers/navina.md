---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/navina/security/navina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.navina.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.navina.ai/articles
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.navina.ai/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.navina.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.navina.ai/legal/general-terms-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Navina-ai
- group: start
  title: ''
  type: Login
  url: https://app.navina.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.navina.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.navina.ai/
- group: auth
  href: https://artifacts.apis.io/navina/conformance/navina-conformance.yml
  title: ''
  type: Compliance
  url: conformance/navina-conformance.yml
- group: design
  href: https://artifacts.apis.io/navina/conformance/navina-conformance.yml
  title: ''
  type: Conformance
  url: conformance/navina-conformance.yml
- group: design
  href: https://artifacts.apis.io/navina/lifecycle/navina-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/navina-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/navina/llms/navina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navina-llms.txt
- group: commercial
  href: https://artifacts.apis.io/navina/plans/navina-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/navina-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/navina/terms/navina-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/navina-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/navina/privacy/navina-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/navina-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/navina/compliance/navina-compliance.yml
  title: ''
  type: Attestations
  url: compliance/navina-compliance.yml
coverage:
  checked: '2026-08-26'
  detail: Navina ships an EHR-embedded clinical AI product and consumes EHR FHIR/HL7 APIs rather than publishing one — its 255-URL sitemap contains no developer, docs or API page, and api.navina.ai is an AWS API Gateway that answers every path, including /openapi.json and /mcp, with HTTP 403 "Missing Authentication Token".
  evidence:
  - status: 200
    url: https://www.navina.ai/sitemap.xml
  - status: 403
    url: https://api.navina.ai/openapi.json
  - status: 404
    url: https://www.navina.ai/openapi.json
  - status: 403
    url: https://docs.navina.ai/
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Navina is a healthcare AI company whose clinician-facing copilot supports value-based care. It ingests data from electronic health records, health information exchanges, insurance claims and care-gap files, then reconciles it into a single "Patient Portrait" that surfaces risk-adjustment (HCC/RAF) insights, quality and care-gap management, ambient clinical documentation and network analytics at the point of care. Navina is delivered as an EHR-embedded application — integrated with Epic, Veradigm/Altera, athenahealth, eClinicalWorks and Cerner via HL7 v2/v3, FHIR and SMART on FHIR/OAuth2 — and is sold to physician groups, health systems, ACOs/MSOs and health plans. It is a consumer of EHR interoperability APIs rather than a publisher of a public developer API: no developer portal, documentation, API reference or machine-readable contract is published, and the api.navina.ai host is a fully authenticated backend.'
image: https://cdn.prod.website-files.com/65df77bb47a7104730575520/65df7e15c4b06e32101057f8_navina_webclip.png
layout: provider
modified: '2026-08-26'
name: Navina
nav: Providers
network: true
overview: 'Navina is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Clinical Decision Support, and Value-Based Care.


  Navina''s developer surface includes engineering blog and 17 more developer resources.'
plans:
- name: Navina Plans Pricing
  plan_count: 0
  slug: navina-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 20.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 20.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/navina/navina-2026-09-02T150728.png
security:
- kind: domain-security
  name: Navina Domain Security
  slug: navina-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Navina Vulnerability Disclosure
  slug: navina-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Navina Trust Center
  slug: navina-trust-center
  summary_line: ISO/IEC 27001:2022, SOC 2 Type II, HIPAA
slug: navina
tags:
- Company
- Healthcare
- Artificial Intelligence
- Clinical Decision Support
- Value-Based Care
- Risk Adjustment
- Electronic Health Records
- FHIR
- Interoperability
- Medical Coding
website: https://www.navina.ai/
---
