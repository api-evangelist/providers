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
- group: auth
  href: https://artifacts.apis.io/paradromics/security/paradromics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paradromics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paradromics.com/
- group: company
  title: ''
  type: About
  url: https://paradromics.com/company/
- group: company
  title: ''
  type: Blog
  url: https://paradromics.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://paradromics.com/feed/
- group: company
  title: ''
  type: News
  url: https://paradromics.com/news/
- group: operate
  title: ''
  type: Support
  url: https://paradromics.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paradromics
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paradromics.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paradromics.com/legal
- group: agent
  href: https://artifacts.apis.io/paradromics/llms/paradromics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paradromics-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/paradromics_stock/
- group: commercial
  href: https://artifacts.apis.io/paradromics/terms/paradromics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paradromics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paradromics/privacy/paradromics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paradromics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paradromics/eligibility/paradromics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paradromics-eligibility.yml
created: '2026-08-02'
description: Paradromics is a clinical-stage neurotechnology company headquartered in Austin, Texas, with a machine-learning and data-science office in Oakland, California, developing high-data-rate implantable brain-computer interfaces (BCI). Founded in 2019 by Matt Angle, the company builds the Connexus BCI, an investigational fully implantable system that records high-resolution intracortical neural activity and transmits it through the skin to an external system that decodes intended speech, text and digital device control for people with severe motor impairment. Connexus holds FDA Breakthrough Device Designations for speech decoding (2023) and digital device control (2024), was accepted into the FDA Total Product Life Cycle Advisory Program, and received an Investigational Device Exemption in November 2025 for the Connect-One Early Feasibility Study (ClinicalTrials.gov NCT07357428). Tempo BCI is a pre-clinical-trial pipeline product. Paradromics publishes no public developer API, SDK
  or machine-readable API contract; its only machine-readable public surface is an llms.txt AI-context file at paradromics.com/llms.txt.
image: https://paradromics.com/wp-content/uploads/2026/07/Paradromics-Brain-Computer-Interface-Platform-Company.png
layout: provider
modified: '2026-08-02'
name: Paradromics
nav: Providers
network: true
overview: 'Paradromics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brain-Computer Interface, Neurotechnology, Medical Devices, and Healthcare.


  Paradromics'' developer surface includes engineering blog, product news, support, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paradromics/paradromics-2026-08-07T191406.png
security:
- kind: domain-security
  name: Paradromics Domain Security
  slug: paradromics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: paradromics
tags:
- Company
- Brain-Computer Interface
- Neurotechnology
- Medical Devices
- Healthcare
- Implantable Devices
- Neural Data
- Assistive Technology
- Clinical Research
- Artificial Intelligence
website: https://paradromics.com/
---
