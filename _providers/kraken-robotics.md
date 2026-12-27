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
- group: agent
  href: https://artifacts.apis.io/kraken-robotics/llms/kraken-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kraken-robotics-llms.txt
- group: agent
  href: https://artifacts.apis.io/kraken-robotics/well-known/kraken-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kraken-robotics-well-known.yml
- group: other
  href: https://artifacts.apis.io/kraken-robotics/hosts/kraken-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kraken-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/kraken-robotics/vendors/kraken-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kraken-robotics-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.krakenrobotics.com/
- group: auth
  href: https://artifacts.apis.io/kraken-robotics/security/kraken-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kraken-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.krakenrobotics.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.krakenrobotics.com/about-us/
- group: other
  title: ''
  type: Products
  url: https://www.krakenrobotics.com/our-products/
- group: other
  title: ''
  type: Services
  url: https://www.krakenrobotics.com/our-services/
- group: operate
  title: ''
  type: Contact
  url: https://www.krakenrobotics.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.krakenrobotics.com/careers/
- group: company
  title: ''
  type: Investors
  url: https://www.krakenrobotics.com/investors/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.krakenrobotics.com/press-releases/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.krakenrobotics.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: Kraken Robotics is a global marine technology company transforming subsea intelligence through advanced sensors, software, and integrated systems. Serving defence, offshore energy, and ocean science markets, the company delivers actionable insights in challenging underwater environments, offering sonar, navigation, imaging, power, communications, monitoring, and data analytics solutions.
layout: provider
modified: '2026-12-05'
name: Kraken Robotics
nav: Providers
network: true
overview: Kraken Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marine, Technology, Subsea, Sensors, and Robotics.
random_paper: 30
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 6.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kraken-robotics/kraken-robotics-2026-12-08T223439.png
security:
- kind: domain-security
  name: Kraken Robotics Domain Security
  slug: kraken-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kraken-robotics
tags:
- Marine
- Technology
- Subsea
- Sensors
- Robotics
website: https://www.krakenrobotics.com
---
