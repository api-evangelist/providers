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
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.journeyclinical.com/resources/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.journeyclinical.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.journeyclinical.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.journeyclinical.com/get-started
- group: start
  title: ''
  type: Login
  url: https://my.journeyclinical.com/users/sign_in
- group: company
  title: ''
  type: Blog
  url: https://www.journeyclinical.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.journeyclinical.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.journeyclinical.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.journeyclinical.com/psychotherapist-terms-of-service
- group: auth
  title: ''
  type: Compliance
  url: https://www.journeyclinical.com/privacy-practices-hipaa
- group: design
  href: https://artifacts.apis.io/journey-clinical/conformance/journey-clinical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/journey-clinical-conformance.yml
- group: auth
  href: https://artifacts.apis.io/journey-clinical/security/journey-clinical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/journey-clinical-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/journey-clinical/llms/journey-clinical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/journey-clinical-llms.txt
- group: commercial
  href: https://artifacts.apis.io/journey-clinical/terms/journey-clinical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/journey-clinical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/journey-clinical/privacy/journey-clinical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/journey-clinical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/journey-clinical/compliance/journey-clinical-compliance.yml
  title: ''
  type: Attestations
  url: compliance/journey-clinical-compliance.yml
- group: other
  href: https://artifacts.apis.io/journey-clinical/eligibility/journey-clinical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/journey-clinical-eligibility.yml
created: '2026-07-17'
description: Journey Clinical is a telehealth platform for ketamine-assisted psychotherapy (KAP). It pairs licensed medical prescribers who manage patient eligibility, prescribing, and clinical monitoring with a member network of independent licensed psychotherapists who deliver the preparation, dosing, and integration therapy sessions. Alongside KAP the company offers standalone medication management and Spravato (esketamine) treatment, operates across 25+ US states, and accepts major insurance plans as well as HSA/FSA payment. Journey Clinical is a HIPAA-covered telehealth provider (publishing a Notice of Privacy Practices) and, as surfaced through the API Evangelist network, does not currently publish a public developer API, OpenAPI specification, SDKs, or developer portal. This profile captures its public identity, compliance posture, and domain security as a company record.
image: https://cdn.prod.website-files.com/659e8f3e14dbb0d3a318012a/66010f2c07fad7c7a17d5b81_fav-256.svg
layout: provider
modified: '2026-10-06'
name: Journey Clinical
nav: Providers
network: true
overview: 'Journey Clinical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telehealth, Mental Health, Healthcare, and Ketamine-Assisted Psychotherapy.


  Journey Clinical''s developer surface includes pricing, signup flow, engineering blog, support, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.2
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/journey-clinical/journey-clinical-2026-07-25T223244.png
security:
- kind: domain-security
  name: Journey Clinical Domain Security
  slug: journey-clinical-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: journey-clinical
tags:
- Company
- Telehealth
- Mental Health
- Healthcare
- Ketamine-Assisted Psychotherapy
- Medication Management
- HIPAA
- Digital Health
website: https://www.journeyclinical.com
---
