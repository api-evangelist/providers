---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Pi-hole Agentic Access
  operation_count: 7
  slug: pi-hole-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: http://pi.hole/api
  baseurl_source: declared
  description: Session authentication.
  name: Pi-hole Auth API
  phrasing_intents:
  - id: createSession
    intent: Log in to Pi-hole and get a session
    question: How do I authenticate against Pi-hole with my admin password?
  - id: deleteSession
    intent: Log out of Pi-hole
    question: How do I log out of Pi-hole and invalidate my session?
  phrasing_ops: 2
  slug: pi-hole-auth-api
- baseURL: http://pi.hole/api
  baseurl_source: declared
  description: DNS blocking configuration.
  name: Pi-hole DNS API
  phrasing_intents:
  - id: getDnsBlockingStatus
    intent: Check whether DNS blocking is on
    question: Is Pi-hole currently blocking ads and trackers?
  phrasing_ops: 1
  slug: pi-hole-dns-api
- baseURL: http://pi.hole/api
  baseurl_source: declared
  description: Manage DNS blocking groups.
  name: Pi-hole Groups API
  phrasing_intents:
  - id: listGroups
    intent: List blocklist groups
    question: Which groups of blocklists are defined on my Pi-hole?
  - id: createGroup
    intent: Create a blocklist group
    question: How do I create a new group of blocklists?
  - id: deleteGroup
    intent: Delete a blocklist group
    question: How do I remove a blocklist group?
  phrasing_ops: 3
  slug: pi-hole-groups-api
- baseURL: http://pi.hole/api
  baseurl_source: declared
  description: Pi-hole instance information.
  name: Pi-hole Info API
  phrasing_intents:
  - id: getVersion
    intent: Get Pi-hole version information
    question: Which version of Pi-hole is my instance running?
  phrasing_ops: 1
  slug: pi-hole-info-api
artifact_total: 13
collections:
- collection_type: open
  name: Pi-hole REST Auth API
  slug: open-pi-hole-auth-api
- collection_type: open
  name: Pi-hole REST Auth DNS API
  slug: open-pi-hole-dns-api
- collection_type: open
  name: Pi-hole REST Auth Groups API
  slug: open-pi-hole-groups-api
- collection_type: open
  name: Pi-hole REST Auth Info API
  slug: open-pi-hole-info-api
- collection_type: open
  name: Pi-hole REST API
  slug: open-pi-hole
common:
- group: other
  href: https://artifacts.apis.io/pi-hole/capabilities/pi-hole-capability-edges.yml
  title: Pi-hole Business Capability Map
  type: CapabilityMap
  url: capabilities/pi-hole-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pi-hole/agentic-access/pi-hole-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pi-hole-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pi-hole/security/pi-hole-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pi-hole-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pi-hole/authentication/pi-hole-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pi-hole-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-pi-hole
- group: company
  title: ''
  type: Website
  url: https://pi-hole.net
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pi-hole.net
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pi-hole
- group: build
  title: ''
  type: Source Code
  url: https://github.com/pi-hole/pi-hole
- group: other
  title: ''
  type: FTL Source
  url: https://github.com/pi-hole/FTL
- group: learn
  title: ''
  type: Discourse Forum
  url: https://discourse.pi-hole.net
- group: other
  title: ''
  type: Donate
  url: https://pi-hole.net/donate/
- group: company
  title: ''
  type: Blog
  url: https://pi-hole.net/blog/
created: '2026-05-11'
description: Pi-hole is an open source network-wide DNS sinkhole that blocks ads, tracking, and unwanted domains across all devices on a local network without requiring per-device software. It runs on lightweight hardware such as Raspberry Pi and offers a web admin interface plus a REST API (introduced in v6 via the pihole-FTL binary) for programmatic management of blocklists, allowlists, groups, clients, DNS settings, and live query logs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pi-hole.png
layout: provider
modified: '2026-05-11'
name: Pi-hole
nav: Providers
network: true
overview: 'Pi-hole publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Auth API, DNS API, Groups API, and 1 more. Tagged areas include DNS, Ad Blocking, Network Security, Privacy, and Open Source.


  The Pi-hole catalog on APIs.io includes 1 Spectral governance ruleset.


  Pi-hole''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Pi-hole API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: pi-hole-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.06
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pi-hole/pi-hole-2026-06-20T191657.png
security:
- kind: authentication
  name: Pi-hole Authentication
  slug: pi-hole-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pi-hole Domain Security
  slug: pi-hole-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pi-hole
tags:
- DNS
- Ad Blocking
- Network Security
- Privacy
- Open Source
- Self-Hosted
website: https://pi-hole.net
---
