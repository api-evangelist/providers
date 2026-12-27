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
api_count: 1
apis:
- description: Direct access to Novoic's speech processing, automated speech recognition, quality control systems, and speech-biomarker models for custom implementations. Access is enterprise/gated; no public develo
  name: Novoic Speech API
  slug: novoic-speech-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/novoic/security/novoic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/novoic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/novoic/security/novoic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novoic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novoic.com
- group: company
  title: ''
  type: Blog
  url: https://blog.novoic.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novoic
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novoic.com/privacy
- group: build
  href: https://artifacts.apis.io/novoic/packages/novoic-packages.yml
  title: ''
  type: Packages
  url: packages/novoic-packages.yml
- group: build
  href: https://artifacts.apis.io/novoic/packages/novoic-packages.yml
  title: ''
  type: SDKs
  url: packages/novoic-packages.yml
- group: design
  href: https://artifacts.apis.io/novoic/conformance/novoic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novoic-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://novoic.com
- group: agent
  href: https://artifacts.apis.io/novoic/llms/novoic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novoic-llms.txt
- group: other
  href: https://artifacts.apis.io/novoic/privacy/novoic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/novoic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/novoic/compliance/novoic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/novoic-compliance.yml
created: '2026-07-17'
description: Novoic is a London-based clinical AI company building speech biomarkers for the early detection of Alzheimer's disease and cognitive impairment. Its technology analyzes how people speak - acoustic and linguistic patterns - to screen for subtle cognitive change in about ten minutes on any smart device. Products include Storyteller (automated, browser-based speech-based cognitive testing), Dashboard (an enterprise platform for running screening programs across sites with AI-assisted triage and analytics), and a Speech API for direct access to their speech processing, automated speech recognition, quality control, and speech-biomarker models. Novoic is deployed across 50+ medical institutions, partners with the Alzheimer's Disease Neuroimaging Initiative, and emphasizes HIPAA/GDPR compliance. It also publishes two open-source feature-extraction libraries, surfboard (audio) and blabla (linguistics).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/novoic.png
layout: provider
modified: '2026-07-20'
name: Novoic
nav: Providers
network: true
overview: 'Novoic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Speech, Healthcare, and Alzheimers.


  Novoic''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/novoic/novoic-2026-08-07T185625.png
security:
- kind: domain-security
  name: Novoic Domain Security
  slug: novoic-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: trust-center
  name: Novoic Trust Center
  slug: novoic-trust-center
  summary_line: HIPAA, GDPR
slug: novoic
tags:
- Company
- Artificial Intelligence
- Speech
- Healthcare
- Alzheimers
- Biomarkers
- Machine Learning
- Digital Health
- Neurology
- Cognitive Assessment
website: https://novoic.com
---
