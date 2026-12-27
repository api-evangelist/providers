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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.blackberry.com/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.blackberry.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.blackberry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blackberry.com/en
- group: docs
  title: ''
  type: APIReference
  url: https://docs.blackberry.com/en/id-comm-collab/blackberry-athoc/blackberry-athoc/7_20/athoc-api
- group: operate
  title: ''
  type: Support
  url: https://www.blackberry.com/en/secure-communications/support/developers/developers-support
- group: company
  title: ''
  type: Blog
  url: https://blogs.blackberry.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blackberry
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blackberry.com/en/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blackberry.com/en/legal/blackberry-solution-license-agreement
- group: agent
  href: https://artifacts.apis.io/blackberry/well-known/blackberry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blackberry-well-known.yml
- group: auth
  href: https://artifacts.apis.io/blackberry/well-known/blackberry-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blackberry-security.txt
- group: auth
  href: https://artifacts.apis.io/blackberry/security/blackberry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackberry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blackberry/security/blackberry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blackberry-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.blackberry.com/en/secure-communications/blackberry-coordinated-vulnerability-disclosure-policy
- group: other
  href: https://artifacts.apis.io/blackberry/privacy/blackberry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blackberry-privacy-policy.yml
created: '2026-07-17'
description: BlackBerry Limited is a Canadian intelligent security software and services company headquartered in Waterloo, Ontario, and listed on the NYSE and TSX as BB. Once known for its smartphones, BlackBerry today builds embedded and cybersecurity software for enterprises and governments. Its portfolio spans QNX (a real-time operating system for automotive and embedded/IoT systems), Cylance AI-driven endpoint protection, BlackBerry UEM (Unified Endpoint Management), BlackBerry AtHoc critical event management and mass notification, BlackBerry SecuSUITE secure voice and messaging, BlackBerry Workspaces secure file sharing, and the BlackBerry Dynamics secure mobility platform. Developers integrate with these products through REST APIs and SDKs, including the BlackBerry UEM Web Services REST API, the BlackBerry AtHoc API (v2, REST with OpenID Connect / OAuth 2 auth), and the BlackBerry Dynamics SDKs for iOS, Android, Cordova, and React Native. This profile was added to the API Evangelist
  network as a portfolio-company lead and enriched by the pipeline from BlackBerry's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blackberry.png
layout: provider
modified: '2026-10-06'
name: Blackberry
nav: Providers
network: true
overview: 'Blackberry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Unified Endpoint Management, Mobile Security, and Secure Communications.


  Blackberry''s developer surface includes documentation, API reference, support, engineering blog, and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blackberry/blackberry-2026-07-25T203242.png
security:
- kind: domain-security
  name: Blackberry Domain Security
  slug: blackberry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Blackberry Vulnerability Disclosure
  slug: blackberry-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: blackberry
tags:
- Company
- Cybersecurity
- Unified Endpoint Management
- Mobile Security
- Secure Communications
- Critical Event Management
- Embedded Systems
- IoT
- Automotive
- QNX
website: https://www.blackberry.com/
---
