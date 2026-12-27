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
  url: https://www.tobii.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tobiipro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tobiipro.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tobiipro.com/python/python-getting-started.html
- group: build
  href: https://artifacts.apis.io/tobii/packages/tobii-packages.yml
  title: ''
  type: SDKs
  url: packages/tobii-packages.yml
- group: build
  href: https://artifacts.apis.io/tobii/packages/tobii-packages.yml
  title: ''
  type: Packages
  url: packages/tobii-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tobii.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.tobii.com/learn-and-support/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tobiipro
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tobii.com/company/privacy-policy
- group: agent
  href: https://artifacts.apis.io/tobii/llms/tobii-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tobii-llms.txt
- group: agent
  href: https://artifacts.apis.io/tobii/well-known/tobii-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tobii-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tobii/security/tobii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tobii-domain-security.yml
- group: other
  href: https://artifacts.apis.io/tobii/privacy/tobii-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tobii-privacy-policy.yml
created: '2026-07-17'
description: Tobii is the global leader in eye tracking and attention computing, headquartered in Danderyd, Sweden and listed on Nasdaq Stockholm. Its developer offering centers on the Tobii Pro SDK — Python (tobii-research), .NET, C and Matlab bindings for streaming gaze and eye-tracking data from Tobii's screen-based and wearable eye trackers — together with the Tobii Pro Glasses 3 API (with official g3pylib Python and .NET client SDKs) and XR / consumer game-integration developer kits. Tobii's technology serves scientific and behavioral research, UX, healthcare, XR/VR, automotive driver monitoring and PC gaming markets.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tobii.png
layout: provider
modified: '2026-07-21'
name: Tobii
nav: Providers
network: true
overview: 'Tobii is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Eye Tracking, Attention Computing, and SDK.


  Tobii''s developer surface includes documentation, getting-started guide, engineering blog, support, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 17.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.51
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tobii/tobii-2026-09-02T163838.png
security:
- kind: domain-security
  name: Tobii Domain Security
  slug: tobii-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tobii
tags:
- Company
- Enterprise
- Eye Tracking
- Attention Computing
- SDK
- Research
- Hardware
- Extended Reality
- Gaze Data
- Behavioral Research
- Sweden
website: https://www.tobii.com
---
