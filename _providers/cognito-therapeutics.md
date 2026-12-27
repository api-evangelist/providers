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
  url: https://www.cognitotx.com/
- group: company
  title: ''
  type: About
  url: https://www.cognitotx.com/about
- group: other
  title: ''
  type: Science
  url: https://www.cognitotx.com/science
- group: build
  title: ''
  type: ClinicalStudies
  url: https://www.cognitotx.com/clinical-studies
- group: other
  title: ''
  type: Resources
  url: https://www.cognitotx.com/resources
- group: operate
  title: ''
  type: PressReleases
  url: https://www.cognitotx.com/resources?category=Press+Releases
- group: other
  title: ''
  type: Publications
  url: https://www.cognitotx.com/resources?category=Publications
- group: company
  title: ''
  type: Careers
  url: https://www.cognitotx.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.cognitotx.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cognitotx.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cognitotx
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/cognito-therapeutics_stock/
- group: auth
  href: https://artifacts.apis.io/cognito-therapeutics/security/cognito-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognito-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cognito-therapeutics/llms/cognito-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cognito-therapeutics-llms.txt
- group: other
  href: https://artifacts.apis.io/cognito-therapeutics/privacy/cognito-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cognito-therapeutics-privacy-policy.yml
created: '2026-08-02'
description: 'Cognito Therapeutics is a clinical-stage neurotechnology company in Cambridge, Massachusetts, founded in 2016 out of MIT research by Ed Boyden and Li-Huei Tsai into the link between gamma-frequency neural oscillations and Alzheimer''s disease progression. Its lead investigational product, Spectris, is a non-invasive at-home neuromodulation device that delivers synchronized 40Hz light and sound stimulation through a headset and glasses for one hour daily, evoking gamma activity to slow cognitive and functional decline in mild-to-moderate Alzheimer''s disease. Spectris AD received FDA Breakthrough Device Designation in 2021, and the company closed an oversubscribed $105M Series C in March 2026 led by Morningside Ventures. Cognito Therapeutics is a medical device and therapeutics company: it publishes a corporate and clinical-information website and no public developer program, API, SDK, or machine-readable contract of any kind.'
image: https://cdn.prod.website-files.com/656e26ef10850ea6428fe577/65aa38ce4ab404d2ce4a2358_Opengraph-Cognito_(2).png
layout: provider
modified: '2026-08-02'
name: Cognito Therapeutics
nav: Providers
network: true
overview: Cognito Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Neurotechnology, and Neuroscience.
random_paper: 17
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cognito-therapeutics/cognito-therapeutics-2026-08-07T163542.png
security:
- kind: domain-security
  name: Cognito Therapeutics Domain Security
  slug: cognito-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cognito-therapeutics
tags:
- Company
- Healthcare
- Medical Devices
- Neurotechnology
- Neuroscience
- Alzheimers Disease
- Clinical Trials
- Digital Therapeutics
- Biotechnology
website: https://www.cognitotx.com/
---
