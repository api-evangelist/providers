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
  href: https://artifacts.apis.io/photonic/security/photonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photonic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photonic.com/
- group: company
  title: ''
  type: About
  url: https://photonic.com/about-us/
- group: other
  title: ''
  type: Products
  url: https://photonic.com/products/
- group: other
  title: ''
  type: Technology
  url: https://photonic.com/technology/
- group: company
  title: ''
  type: Blog
  url: https://photonic.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://photonic.com/blog/feed/
- group: company
  title: ''
  type: PressRoom
  url: https://photonic.com/press-room/
- group: other
  title: ''
  type: Resources
  url: https://photonic.com/resources/
- group: company
  title: ''
  type: Careers
  url: https://photonic.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://photonic.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PhotonicInc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photonic.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photonic.com/terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/photonic/llms/photonic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photonic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/photonic/terms/photonic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/photonic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/photonic/privacy/photonic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/photonic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/photonic/eligibility/photonic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/photonic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/photonic/ai-preferences/photonic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/photonic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/photonic/data-license/photonic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/photonic-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Photonic Inc. is a pre-commercial quantum-hardware company whose entire web presence is a WordPress marketing site — /developers/, /docs/ and /api/ all return 404, no OpenAPI/Swagger responds at any probed path, every /.well-known/ path 404s, and the PhotonicInc GitHub org holds a single QLDPC research repository with no client library, so there is no developer program to profile rather than one we could not reach.
  evidence:
  - status: 404
    url: https://photonic.com/developers/
  - status: 404
    url: https://photonic.com/openapi.json
  - status: 404
    url: https://photonic.com/.well-known/agent-card.json
  - status: 200
    url: https://photonic.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/PhotonicInc
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Photonic Inc. is a Vancouver, British Columbia deep-tech company founded in 2016 by Dr. Stephanie Simmons and led by CEO Dr. Paul Terry, building distributed, fault-tolerant quantum computing and quantum networking on silicon T centre spin-photon qubits. Its "Entanglement First" architecture couples qubits that compute, store and emit telecom-band photons natively, so individual modules can be entangled over ordinary telecom fibre rather than scaled inside a single dilution refrigerator, and its SHYPS QLDPC error-correction codes cut the physical-qubit overhead of fault tolerance. Backed by Microsoft, British Columbia Investment Management Corp, RBC and TELUS, selected for Stage B of DARPA''s Quantum Benchmarking Initiative, and intending to deliver quantum computing through Azure and private systems. As of this profile Photonic is pre-commercial from an integration standpoint: it publishes no API, SDK, developer portal or machine-readable contract of any kind.'
image: https://photonic.com/wp-content/uploads/2026/02/cropped-Photonic_Symbol_Blue_white_space-192x192.png
layout: provider
modified: '2026-08-26'
name: Photonic
nav: Providers
network: true
overview: 'Photonic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Quantum Networking, Silicon Photonics, and Semiconductors.


  Photonic''s developer surface includes engineering blog and 19 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/photonic/photonic-2026-09-02T151158.png
security:
- kind: domain-security
  name: Photonic Domain Security
  slug: photonic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: photonic
tags:
- Company
- Quantum Computing
- Quantum Networking
- Silicon Photonics
- Semiconductors
- Deep Tech
- Research
- Hardware
- Canada
website: https://photonic.com/
---
