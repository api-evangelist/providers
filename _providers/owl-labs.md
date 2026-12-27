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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://resources.owllabs.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://owllabs.com
- group: operate
  title: ''
  type: Support
  url: https://support.owllabs.com/
- group: company
  title: ''
  type: Blog
  url: https://resources.owllabs.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.owllabs.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.owllabs.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.owllabs.com/security
- group: auth
  href: https://artifacts.apis.io/owl-labs/security/owl-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owl-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/owl-labs/security/owl-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/owl-labs-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/owl-labs/terms/owl-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/owl-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/owl-labs/privacy/owl-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/owl-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/owl-labs/eligibility/owl-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/owl-labs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/owl-labs/data-license/owl-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/owl-labs-data-license.yml
created: '2026-07-17'
description: Owl Labs is a Boston-based video conferencing hardware and software company building smart devices for hybrid meetings. Its flagship Meeting Owl line is a 360-degree AI-powered camera, microphone, and speaker that automatically focuses on whoever is speaking, alongside accessories such as the Owl Bar, Whiteboard Owl, and Expansion Mic. The Nest is its cloud fleet-management platform for provisioning, updating, and monitoring deployed devices across an organization. Owl Labs sells to enterprises, schools, and distributed teams, and publishes an annual State of Hybrid Work report. It was surfaced as a portfolio company of Matrix Partners and Playground Global. Owl Labs does not currently publish a public developer API, SDK, or webhook surface; this profile captures its identity, security posture, and public web properties.
image: https://www.owllabs.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at api.owllabs.com over HTTP.
  name: Owl Labs MCP Server
  slug: owl-labs
modified: '2026-10-06'
name: Owl Labs
nav: Providers
network: true
overview: 'Owl Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Video Conferencing, Hardware, and Hybrid Work.


  Owl Labs'' developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 9.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.87
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/owl-labs/owl-labs-2026-08-07T191152.png
security:
- kind: domain-security
  name: Owl Labs Domain Security
  slug: owl-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Owl Labs Vulnerability Disclosure
  slug: owl-labs-vulnerability-disclosure
  summary_line: disclosure policy published
slug: owl-labs
tags:
- Company
- B2B
- Video Conferencing
- Hardware
- Hybrid Work
- Collaboration
- Meeting Rooms
- Devices
website: https://owllabs.com
---
