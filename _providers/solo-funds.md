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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://solofunds.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.solofunds.com/
- group: design
  href: https://artifacts.apis.io/solo-funds/lifecycle/solo-funds-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solo-funds-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/solo-funds/security/solo-funds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solo-funds-domain-security.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://solofunds.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: SoLo Funds is a Techstars-backed, Los Angeles fintech that operates a community-driven peer-to-peer lending marketplace delivered as a consumer mobile app for iOS and Android. Members request small, short-term loans that other members choose to fund, with borrowers offering an optional tip and donation rather than mandated interest, positioning the platform as a member-to-member alternative to payday and overdraft borrowing. SoLo Funds is a consumer financial-services product and does not publish a public developer API, SDK, or developer portal; its only publicly reachable operational surface is a hosted status page.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solo-funds.png
layout: provider
modified: '2026-07-21'
name: SoLo Funds
nav: Providers
network: true
overview: SoLo Funds is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and Peer-to-Peer.
random_paper: 34
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.89
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solo-funds/solo-funds-2026-09-02T160125.png
security:
- kind: domain-security
  name: SoLo Funds Domain Security
  slug: solo-funds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solo-funds
tags:
- Company
- Financial Services
- Fintech
- Lending
- Peer-to-Peer
- Personal Finance
- Mobile
website: https://solofunds.com/
---
