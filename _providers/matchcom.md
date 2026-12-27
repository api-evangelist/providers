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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/matchcom/well-known/matchcom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matchcom-well-known.yml
- group: other
  href: https://artifacts.apis.io/matchcom/hosts/matchcom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/matchcom-hosts.yml
- group: other
  href: https://artifacts.apis.io/matchcom/vendors/matchcom-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/matchcom-vendors.yml
- group: auth
  href: https://artifacts.apis.io/matchcom/security/matchcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matchcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.match.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.match.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://help.match.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.match.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.match.com/masp/en-us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.match.com/masp/en-us/privacy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://help.match.com/mcp
  - status: 403
    url: https://www.match.com/api/mcp
  - status: 200
    url: http://www.match.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Match.com is a leading online dating service that connects singles worldwide through its web platform and mobile apps. The site offers personalized matchmaking, profile browsing, messaging, and various subscription features. It provides resources such as safety tips, help center, and privacy policies, and maintains a blog and corporate information pages. Match.com serves a broad audience across the United States and internationally, emphasizing secure and user-friendly dating experiences.
image: https://images.match.com/og/match.jpg
layout: provider
modified: '2026-12-24'
name: Match.com
nav: Providers
network: true
overview: 'Match.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dating, Online Dating, Social, and Matchmaking.


  Match.com''s developer surface includes documentation, support, engineering blog, and 7 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Match.com Domain Security
  slug: matchcom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matchcom
tags:
- Company
- Dating
- Online Dating
- Social
- Matchmaking
- Relationships
website: https://www.match.com/
---
