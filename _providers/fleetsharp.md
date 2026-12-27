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
- group: auth
  title: ''
  type: Security
  url: https://www.fleetsharp.com/security-policy
- group: other
  href: https://artifacts.apis.io/fleetsharp/vendors/fleetsharp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fleetsharp-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.fleetsharp.com/?rb.routing.mode=proxy&rb.routing.signature=236106
- group: auth
  href: https://artifacts.apis.io/fleetsharp/well-known/fleetsharp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fleetsharp-security.txt
- group: auth
  href: https://artifacts.apis.io/fleetsharp/well-known/fleetsharp-fleetsharp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fleetsharp-fleetsharp-security.txt
- group: agent
  href: https://artifacts.apis.io/fleetsharp/well-known/fleetsharp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fleetsharp-well-known.yml
- group: other
  href: https://artifacts.apis.io/fleetsharp/hosts/fleetsharp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fleetsharp-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.fleetsharp.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.fleetsharp.com/
- group: auth
  href: https://artifacts.apis.io/fleetsharp/security/fleetsharp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fleetsharp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fleetsharp/security/fleetsharp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetsharp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fleetsharp.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fleetsharp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fleetsharp.com/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://activate.fleetsharp.com/getstarted/
- group: commercial
  href: https://artifacts.apis.io/fleetsharp/terms/fleetsharp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fleetsharp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fleetsharp/privacy/fleetsharp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fleetsharp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fleetsharp/eligibility/fleetsharp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fleetsharp-eligibility.yml
coverage:
  checked: '2026-10-28'
  detail: The site provides no developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://www.fleetsharp.com/
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: FleetSharp provides GPS-based fleet tracking solutions, offering real-time vehicle location, driver behavior monitoring, equipment tracking, dash camera integration, and fuel cost reduction tools. Their platform enables businesses to improve safety, efficiency, and asset utilization through powerful mapping, alerts, and analytics.
image: https://www.fleetsharp.com/assets/images/heroimages/tool-tracker.jpg
layout: provider
modified: '2026-10-28'
name: FleetSharp
nav: Providers
network: true
overview: 'FleetSharp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include GPS, Fleet Tracking, Asset Management, Dash Cameras, and Software.


  FleetSharp''s developer surface includes support, documentation, getting-started guide, and 15 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 18.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 19.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fleetsharp/fleetsharp-2026-11-03T132130.png
security:
- kind: domain-security
  name: FleetSharp Domain Security
  slug: fleetsharp-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FleetSharp Vulnerability Disclosure
  slug: fleetsharp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fleetsharp
tags:
- GPS
- Fleet Tracking
- Asset Management
- Dash Cameras
- Software
website: https://fleetsharp.com/
---
