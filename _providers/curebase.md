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
  type: Website
  url: https://www.curebase.ai/
- group: company
  title: ''
  type: About
  url: https://www.curebase.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.curebase.ai/news
- group: operate
  title: ''
  type: Support
  url: https://www.curebase.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.curebase.ai/schedule-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.curebase.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.curebase.ai/privacy-policy
- group: design
  href: https://artifacts.apis.io/curebase/conformance/curebase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curebase-conformance.yml
- group: auth
  href: https://artifacts.apis.io/curebase/conformance/curebase-conformance.yml
  title: ''
  type: Compliance
  url: conformance/curebase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/curebase/llms/curebase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curebase-llms.txt
- group: agent
  href: https://artifacts.apis.io/curebase/well-known/curebase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/curebase-well-known.yml
- group: auth
  href: https://artifacts.apis.io/curebase/security/curebase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curebase-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/curebase/terms/curebase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curebase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curebase/privacy/curebase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curebase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curebase/eligibility/curebase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curebase-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/curebase/data-license/curebase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curebase-data-license.yml
created: '2026-07-17'
description: 'Curebase is a San Francisco-based clinical trials technology company (founded 2017) that provides a modern, AI-native eClinical platform for sponsors, CROs, biotechs, MedTech companies, and research sites. The platform unifies the full trial lifecycle in one system: ePRO/eCOA (electronic patient-reported and clinical outcome assessments), eConsent (digital informed consent), EDC (electronic data capture), patient recruitment and screening, participant engagement and retention tooling, and site management. Curebase also ships Sitebase, a free eClinical suite for research sites, and Hope, a conversational AI voice agent. It supports decentralized and hybrid trial models natively. Curebase is a private, venture-backed company (Series B led by Industry Ventures; investors include GGV Capital, Acrew, Gilead, and others). It is SOC 2 Type II certified and GDPR compliant. Curebase does not publish a public developer API or API documentation; integration is handled through enterprise
  engagements.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/curebase.png
layout: provider
modified: '2026-07-18'
name: Curebase
nav: Providers
network: true
overview: 'Curebase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Clinical Trials, E Clinical, and Life Sciences.


  Curebase''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curebase/curebase-2026-07-25T210932.png
security:
- kind: domain-security
  name: Curebase Domain Security
  slug: curebase-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: curebase
tags:
- Company
- Health
- Clinical Trials
- E Clinical
- Life Sciences
- Healthcare
- Decentralized Clinical Trials
- Electronic Data Capture
- Patient Engagement
website: https://www.curebase.ai/
---
