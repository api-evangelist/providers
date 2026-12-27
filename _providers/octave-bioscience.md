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
  href: https://artifacts.apis.io/octave-bioscience/security/octave-bioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octave-bioscience-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/octave-bioscience/security/octave-bioscience-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/octave-bioscience-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/octave-bioscience/llms/octave-bioscience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octave-bioscience-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.octavebio.com/
- group: company
  title: ''
  type: About
  url: https://www.octavebio.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.octavebio.com/contact
- group: company
  title: ''
  type: News
  url: https://www.octavebio.com/news
- group: other
  title: ''
  type: Resources
  url: https://www.octavebio.com/resources
- group: company
  title: ''
  type: Careers
  url: https://www.octavebio.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.octavebio.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.octavebio.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.octavebio.com/trust-center
- group: other
  title: ''
  type: Profile
  url: https://forgeglobal.com/octave-bioscience_stock/
- group: commercial
  href: https://artifacts.apis.io/octave-bioscience/terms/octave-bioscience-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/octave-bioscience-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/octave-bioscience/privacy/octave-bioscience-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/octave-bioscience-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/octave-bioscience/compliance/octave-bioscience-compliance.yml
  title: ''
  type: Attestations
  url: compliance/octave-bioscience-compliance.yml
- group: other
  href: https://artifacts.apis.io/octave-bioscience/eligibility/octave-bioscience-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/octave-bioscience-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/octave-bioscience/data-license/octave-bioscience-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/octave-bioscience-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: Octave Bioscience runs a Webflow marketing site for a lab-developed blood test; test ordering is a paper form or a provider contact form routed to Quest Diagnostics, and api./developer./docs./ portal./app.octavebio.com do not resolve in DNS, so there is no developer surface to read.
  evidence:
  - status: 404
    url: https://www.octavebio.com/openapi.json
  - status: 404
    url: https://www.octavebio.com/.well-known/api-catalog
  - status: 404
    url: https://www.octavebio.com/llms.txt
  - status: 200
    url: https://www.octavebio.com/providers
  - status: 200
    url: https://www.octavebio.com/trust-center
  reason: no-developer-program
  state: none
created: '2026-08-04'
description: Octave Bioscience is a precision neurology company founded in 2014 and headquartered in Menlo Park, California, that develops blood-based multi-protein biomarker tests for chronic neurological disease. Its commercially available Octave Multiple Sclerosis Disease Activity (MSDA) Test measures a panel of serum proteins to produce a quantitative disease activity score used alongside clinical and imaging assessment, and is available across the United States through a strategic collaboration with Quest Diagnostics. The company is also developing a Multiple Sclerosis Disease Progression (MSDP) test and a Parkinson's disease biomarker assay supported by a Michael J. Fox Foundation grant. Octave publishes a public trust center documenting HITRUST, ISO/IEC 27001:2022, ISO/IEC 42001:2023, HIPAA and GDPR posture, but operates no public developer program, API reference, SDK or machine-readable specification.
image: https://cdn.prod.website-files.com/69ea29820ae8c216aa6d3eb3/69ee5d8d78bf430b8d8cc256_octave_logo.svg
layout: provider
modified: '2026-08-04'
name: Octave Bioscience
nav: Providers
network: true
overview: 'Octave Bioscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Diagnostics, and Neurology.


  Octave Bioscience''s developer surface includes support, product news, and 16 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 15.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/octave-bioscience/octave-bioscience-2026-08-07T185938.png
security:
- kind: domain-security
  name: Octave Bioscience Domain Security
  slug: octave-bioscience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Octave Bioscience Trust Center
  slug: octave-bioscience-trust-center
  summary_line: HITRUST, ISO/IEC 27001:2022, ISO/IEC 42001:2023, HIPAA, GDPR
slug: octave-bioscience
tags:
- Company
- Healthcare
- Life Sciences
- Diagnostics
- Neurology
- Precision Medicine
- Biotechnology
- Laboratory Testing
- Multiple Sclerosis
website: https://www.octavebio.com/
---
