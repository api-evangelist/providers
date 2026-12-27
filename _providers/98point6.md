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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/98point6/security/98point6-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/98point6-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.98point6.com/
- group: company
  title: ''
  type: Blog
  url: https://www.98point6.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://help.98point6.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/98point6
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.98point6.com/legal-and-privacy/#licenseagreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.98point6.com/legal-and-privacy/#privacypolicy
- group: auth
  title: ''
  type: Security
  url: https://www.98point6.com/responsible-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/98point6/well-known/98point6-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/98point6-security.txt
- group: agent
  href: https://artifacts.apis.io/98point6/well-known/98point6-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/98point6-well-known.yml
- group: auth
  href: https://artifacts.apis.io/98point6/security/98point6-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/98point6-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/98point6/llms/98point6-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/98point6-llms.txt
- group: design
  href: https://artifacts.apis.io/98point6/conformance/98point6-conformance.yml
  title: ''
  type: Conformance
  url: conformance/98point6-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/98point6/terms/98point6-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/98point6-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/98point6/privacy/98point6-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/98point6-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/98point6/eligibility/98point6-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/98point6-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/98point6/data-license/98point6-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/98point6-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: 98point6 licenses its virtual care platform — including the HL7/FHIR EMR integration and the branded-patient-experience SDK its own platform page advertises — only under a commercial agreement, so the entire public web presence is a fifteen-page WordPress marketing site whose only route to the integration surface is the "schedule a demo" form; developer.98point6.com, docs.98point6.com and api.98point6.com do not resolve in DNS at all.
  evidence:
  - status: 200
    url: https://www.98point6.com/platform/
  - status: 200
    url: https://www.98point6.com/campaign/schedule-demo/
  - status: 404
    url: https://www.98point6.com/developers/
  - status: 404
    url: https://www.98point6.com/.well-known/api-catalog
  - status: 404
    url: https://www.98point6.com/openapi.json
  - status: 200
    url: https://github.com/98point6
  reason: sales-gate
  state: gated
created: '2026-08-06'
description: 98point6 Technologies is a Seattle-based digital health software company, founded in 2015, that builds and licenses a cloud-based virtual care platform to health systems, payers and virtual care providers. After selling its own care-delivery division in 2023 it operates purely as a licensed software provider. The platform combines an AI-driven Automated Assistant for patient intake and visit documentation, a web-based Clinician Console with automated clinical decision support, and a white-labeled patient application, covering both asynchronous and real-time (messaging, audio, video) care. It advertises HL7 and FHIR based EMR integration with Epic and Cerner, SSO for patient login, and an SDK for building a fully branded patient experience, but that integration surface is delivered under a licensing agreement, so no developer portal, API reference or machine-readable specification is published publicly.
image: https://staging-marketing-uploads-gravitate-98point6-com.s3.us-west-2.amazonaws.com/uploads/2023/05/31164354/cropped-Brand_icon_transparent_bg-192x192.png
layout: provider
modified: '2026-08-06'
name: 98point6 Technologies
nav: Providers
network: true
overview: '98point6 Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Virtual Care, and Digital Health.


  98point6 Technologies'' developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 12.1
      score: 21.0
      weight: 0.15
    base: 16.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/98point6/98point6-2026-08-07T160721.png
security:
- kind: domain-security
  name: 98point6 Technologies Domain Security
  slug: 98point6-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 98point6 Technologies Vulnerability Disclosure
  slug: 98point6-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: 98point6
tags:
- Company
- Healthcare
- Telehealth
- Virtual Care
- Digital Health
- Electronic Health Records
- Clinical Decision Support
- Artificial Intelligence
- Software
website: https://www.98point6.com/
---
