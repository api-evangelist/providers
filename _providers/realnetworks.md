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
  href: https://artifacts.apis.io/realnetworks/security/realnetworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realnetworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.realnetworks.com
- group: operate
  title: ''
  type: Support
  url: https://www.realnetworks.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.realnetworks.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.realnetworks.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/realnetworks/llms/realnetworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realnetworks-llms.txt
- group: commercial
  href: https://artifacts.apis.io/realnetworks/terms/realnetworks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/realnetworks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/realnetworks/privacy/realnetworks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/realnetworks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/realnetworks/eligibility/realnetworks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/realnetworks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/realnetworks/ai-preferences/realnetworks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/realnetworks-ai-preferences.yml
created: '2026-07-17'
description: RealNetworks is a Seattle-based technology company that pairs AI-powered computer-vision and secure-communication products with its long-running consumer media brands. Its portfolio includes SAFR (facial recognition for security and retail loss prevention), Kontxt (AI messaging and voice security for CPaaS platforms, Telcos, and MNOs), GameHouse (cross-device casual gaming), and RealPlayer (media playback). Product APIs for SAFR and Kontxt are delivered through authenticated partner portals rather than an open developer portal; the historical Real Developer Program (developer.real.com) is no longer live, and no public OpenAPI specification was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/realnetworks.png
layout: provider
modified: '2026-07-20'
name: RealNetworks
nav: Providers
network: true
overview: 'RealNetworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Facial Recognition, Computer Vision, Messaging Security, and CPaaS.


  RealNetworks'' developer surface includes support and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 20.4
      score: 7.5
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/realnetworks/realnetworks-2026-09-02T153001.png
security:
- kind: domain-security
  name: RealNetworks Domain Security
  slug: realnetworks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: realnetworks
tags:
- Company
- Facial Recognition
- Computer Vision
- Messaging Security
- CPaaS
- Gaming
- Media
- Artificial Intelligence
website: http://www.realnetworks.com
---
