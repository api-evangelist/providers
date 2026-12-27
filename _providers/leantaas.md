---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://leantaas.com/
- group: company
  title: ''
  type: Blog
  url: https://leantaas.com/resources/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leantaas
- group: operate
  title: ''
  type: Support
  url: https://leantaas.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leantaas.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leantaas.com/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.leantaas.com/
- group: auth
  href: https://artifacts.apis.io/leantaas/security/leantaas-trust-center.yml
  title: ''
  type: Compliance
  url: security/leantaas-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leantaas/security/leantaas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leantaas-domain-security.yml
- group: design
  href: https://artifacts.apis.io/leantaas/conformance/leantaas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leantaas-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leantaas/well-known/leantaas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leantaas-well-known.yml
- group: agent
  href: https://artifacts.apis.io/leantaas/llms/leantaas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leantaas-llms.txt
- group: commercial
  href: https://artifacts.apis.io/leantaas/terms/leantaas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leantaas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leantaas/privacy/leantaas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leantaas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leantaas/compliance/leantaas-compliance.yml
  title: ''
  type: Attestations
  url: compliance/leantaas-compliance.yml
- group: other
  href: https://artifacts.apis.io/leantaas/eligibility/leantaas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leantaas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leantaas/ai-preferences/leantaas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leantaas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leantaas/data-license/leantaas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leantaas-data-license.yml
created: '2026-07-17'
description: 'LeanTaaS is a healthcare capacity-management software company founded in 2010 and headquartered in Santa Clara, California. Its iQueue product line applies lean principles and predictive and prescriptive machine learning to hospital operations, helping health systems raise utilization of assets they already own — operating rooms, infusion chairs and inpatient beds — instead of building new capacity. Products include iQueue for Operating Rooms, iQueue for Infusion Centers, iQueue for Inpatient Flow, the iQueue Autopilot generative-AI layer, and accompanying transformation services. LeanTaaS reports serving more than 1,000 hospitals and centers across the United States and has been majority-owned by Bain Capital since 2022. LeanTaaS operates no public API program: there is no developer portal, API reference, OpenAPI description, SDK or sandbox, and EHR integration is contracted per health system rather than published.'
image: https://leantaas.com/wp-content/uploads/2022/10/LeanTaaS_Main_Logo.svg
layout: provider
modified: '2026-07-19'
name: LeanTaaS
nav: Providers
network: true
overview: 'LeanTaaS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Systems, Hospital Operations, and Capacity Management.


  LeanTaaS''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 12.1
      score: 14.4
      weight: 0.15
    base: 19.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leantaas/leantaas-2026-07-25T224741.png
security:
- kind: domain-security
  name: LeanTaaS Domain Security
  slug: leantaas-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: LeanTaaS Trust Center
  slug: leantaas-trust-center
  summary_line: HITRUST CSF, SOC 2, HIPAA
slug: leantaas
tags:
- Company
- Healthcare
- Health Systems
- Hospital Operations
- Capacity Management
- Artificial Intelligence
- Machine Learning
- Predictive Analytics
- Scheduling
- Software-as-a-Service
website: https://leantaas.com/
---
