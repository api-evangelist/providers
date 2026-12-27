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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/xenex-disinfection-services/security/xenex-disinfection-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xenex-disinfection-services-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xenex.com/
- group: company
  title: ''
  type: Blog
  url: https://xenex.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://xenex.com/xenex-xtra-care/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xenex.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://dms.xenex.com/Account/Login
- group: agent
  href: https://artifacts.apis.io/xenex-disinfection-services/llms/xenex-disinfection-services-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xenex-disinfection-services-llms.txt
- group: agent
  href: https://artifacts.apis.io/xenex-disinfection-services/well-known/xenex-disinfection-services-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xenex-disinfection-services-well-known.yml
- group: other
  href: https://artifacts.apis.io/xenex-disinfection-services/privacy/xenex-disinfection-services-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xenex-disinfection-services-privacy-policy.yml
created: '2026-07-17'
description: Xenex Disinfection Services is a San Antonio, Texas-based medical technology company founded in 2008 by Johns Hopkins-trained epidemiologists Dr. Mark Stibich and Dr. Julie Stachowiak. Its LightStrike+ pulsed-xenon UV robot is the first FDA-authorized whole-room microbial reduction device, used by hospitals to destroy pathogens like C. difficile on surfaces; the portfolio also includes the LightStrike6 robot, the Deactivate handheld LED unit, and the TrackMate digital cleaning-event tracking system with a client portal at dms.xenex.com. Added to the API Evangelist network as a Battery Ventures portfolio company; enrichment probing found no public developer API, SDK, or developer portal, but the company does publish an llms.txt company profile on its website.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xenex-disinfection-services.png
layout: provider
modified: '2026-07-21'
name: Xenex Disinfection Services
nav: Providers
network: true
overview: 'Xenex Disinfection Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, UV Disinfection, Medical Devices, Healthcare, and Infection Prevention.


  Xenex Disinfection Services'' developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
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
screenshot: https://apis.io/screenshots/xenex-disinfection-services/xenex-disinfection-services-2026-09-02T171125.png
security:
- kind: domain-security
  name: Xenex Disinfection Services Domain Security
  slug: xenex-disinfection-services-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xenex-disinfection-services
tags:
- Company
- UV Disinfection
- Medical Devices
- Healthcare
- Infection Prevention
- Robotics
- Hospital Operations
website: https://xenex.com/
---
