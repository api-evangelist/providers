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
- group: other
  href: https://artifacts.apis.io/beewise/hosts/beewise-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/beewise-hosts.yml
- group: other
  href: https://artifacts.apis.io/beewise/vendors/beewise-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/beewise-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://beewise.ag/media
- group: docs
  title: ''
  type: Documentation
  url: https://dev.beewise.ag/
- group: company
  title: ''
  type: BlogRSS
  url: https://beewise.ag/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.beewise.ag/
- group: company
  title: ''
  type: About
  url: https://beewise.ag/about-us
- group: company
  title: ''
  type: Blog
  url: https://beewise.ag/blog
- group: operate
  title: ''
  type: Support
  url: https://beewise.ag/contact
- group: start
  title: ''
  type: SignUp
  url: https://beewise.ag/get-started
- group: start
  title: ''
  type: Login
  url: https://grower.beewise.ag/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beewise.ag/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beewise.ag/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/beewise/security/beewise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beewise-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/beewise/terms/beewise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beewise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beewise/privacy/beewise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beewise-privacy-policy.yml
coverage:
  checked: '2026-12-19'
  detail: Developer portal requires login and provides no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://dev.beewise.ag/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Beewise is an agricultural technology company building the BeeHome, an AI- and robotics-enabled beehive that autonomously monitors, cares for, and protects honeybee colonies to reduce colony loss and deliver reliable pollination. Founded to address bee colony collapse, Beewise combines computer vision, robotics, and cloud software to detect pests and disease, regulate hive climate, and dispatch precision pollination for growers. The company serves growers with guaranteed pollination services, beekeepers with technology-enhanced hive management, and property owners through its Bees for Buildings program. Beewise is a venture-backed company (Insight Partners portfolio) surfaced into the API Evangelist network; it operates a customer grower portal but publishes no public developer API, SDK, or documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beewise.png
layout: provider
modified: '2026-10-06'
name: Beewise
nav: Providers
network: true
overview: 'Beewise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Robotics, and Artificial Intelligence.


  Beewise''s developer surface includes documentation, engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.74
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beewise/beewise-2026-07-25T202650.png
security:
- kind: domain-security
  name: Beewise Domain Security
  slug: beewise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beewise
tags:
- Company
- Agriculture
- AgTech
- Robotics
- Artificial Intelligence
- IoT
- Sustainability
- Pollination
website: https://www.beewise.ag/
---
