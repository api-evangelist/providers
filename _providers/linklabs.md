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
    agentic_access: derived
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
    markdown_negotiation: true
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
  score: 2.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Link Labs Agentic Access
  operation_count: 1
  slug: linklabs-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Documentation for Link Labs IoT location services platform.
  name: Link Labs Documentation API
  slug: link-labs-documentation-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/linklabs/agentic-access/linklabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linklabs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/linklabs/rules/linklabs-rules.yml
  title: ''
  type: Spectral
  url: rules/linklabs-rules.yml
- group: design
  href: https://artifacts.apis.io/linklabs/vocabulary/linklabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linklabs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/linklabs/conformance/linklabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linklabs-conformance.yml
- group: other
  href: https://artifacts.apis.io/linklabs/hosts/linklabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linklabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/linklabs/vendors/linklabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linklabs-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.link-labs.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.link-labs.com/news/news/item-4
- group: other
  title: ''
  type: Leadership
  url: https://www.link-labs.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.link-labs.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.link-labs.com/documentation/ll-lte-m-modules-ll-lte-m-vzn-se-development-kit-quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.link-labs.com/
- group: auth
  href: https://artifacts.apis.io/linklabs/security/linklabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linklabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.link-labs.com
coverage:
  checked: '2026-12-06'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.link-labs.com/documentation-home
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Link Labs provides global IoT location services technology, delivering real‑time asset visibility and tracking for enterprises across manufacturing, logistics, healthcare, elections and other industries. Their AirFinder platform offers indoor and outdoor Bluetooth‑based RTLS, BLE tags with environmental sensors, and a cloud dashboard for monitoring, alerts and analytics.
image: https://www.link-labs.com/hubfs/logo-web.png
layout: provider
modified: '2026-12-05'
name: Link Labs
nav: Providers
network: true
overview: 'Link Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IoT, Asset Tracking, Location Services, Real-Time Data, and Enterprise.


  The Link Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Link Labs'' developer surface includes engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Link Labs API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: linklabs-rules
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 15.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linklabs/linklabs-2026-12-08T224835.png
security:
- kind: domain-security
  name: Link Labs Domain Security
  slug: linklabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linklabs
tags:
- IoT
- Asset Tracking
- Location Services
- Real-Time Data
- Enterprise
website: https://www.link-labs.com
---
