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
  url: https://www.theker.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theker
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theker.ai/politica-de-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theker.ai/aviso-legal
- group: auth
  href: https://artifacts.apis.io/theker/security/theker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theker-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/theker/terms/theker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/theker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/theker/privacy/theker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/theker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/theker/eligibility/theker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/theker-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/theker/data-license/theker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/theker-data-license.yml
created: '2026-07-17'
description: 'Theker (THEKER Robotics) is a Barcelona-based robotics and artificial intelligence company whose stated mission is "solving 100% of physical work" — building humanoid and physical-AI systems it frames as "a power beyond human" and "the next frontier of robotics and intelligence." The company is at a stealth stage: its public site is a landing page and careers portal with product details deliberately withheld ("Details remain secured"). Its public GitHub organization (THEKER Robotics, Spain) works in the physical-AI/ROS 2 stack — forks of the ZED ROS 2 wrapper, NVIDIA cuRobo CUDA motion planning, and Meta SAM 3 perception. Backed by CRV. No public developer API, documentation, or SDK is published yet; this profile captures its identity and public surface pending a developer platform.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/theker.png
layout: provider
modified: '2026-07-21'
name: Theker
nav: Providers
network: true
overview: Theker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Humanoid Robots, and Physical AI.
random_paper: 3
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.95
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/theker/theker-2026-10-11T194525.png
security:
- kind: domain-security
  name: Theker Domain Security
  slug: theker-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: theker
tags:
- Company
- Robotics
- Artificial Intelligence
- Humanoid Robots
- Physical AI
- Automation
- ROS
website: https://www.theker.ai/
---
