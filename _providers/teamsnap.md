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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/teamsnap/conformance/teamsnap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teamsnap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teamsnap/llms/teamsnap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teamsnap-llms.txt
- group: other
  href: https://artifacts.apis.io/teamsnap/hosts/teamsnap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teamsnap-hosts.yml
- group: other
  href: https://artifacts.apis.io/teamsnap/vendors/teamsnap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teamsnap-vendors.yml
- group: build
  href: https://artifacts.apis.io/teamsnap/packages/teamsnap-packages.yml
  title: ''
  type: SDKs
  url: packages/teamsnap-packages.yml
- group: build
  href: https://artifacts.apis.io/teamsnap/packages/teamsnap-packages.yml
  title: ''
  type: Packages
  url: packages/teamsnap-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teamsnap.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.teamsnap.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teamsnap.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teamsnap.com/pricing
- group: start
  title: ''
  type: Login
  url: https://go.teamsnap.com/login/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://www.teamsnap.com/brands/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.teamsnap.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.teamsnap.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamsnap
- group: auth
  href: https://artifacts.apis.io/teamsnap/security/teamsnap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamsnap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teamsnap.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://api.teamsnap.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: TeamSnap provides a leading platform for youth sports team, club, and league management, enabling coaches, parents, and players to organize schedules, communications, payments, and rosters. With over 15 years of experience, the service offers mobile apps, web tools, and integrations that simplify season planning, registration, and real‑time updates for sports organizations across the United States.
image: https://cdn.prod.website-files.com/6a82d14b9117f57d1fb06f4c/6af220de7eac7c7eb29c5cc2_teamsnap.com-opengraph-1-updated.png
layout: provider
modified: '2026-12-17'
name: TeamSnap
nav: Providers
network: true
overview: 'TeamSnap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Youth, Team Management, Software-as-a-Service, and Collaboration.


  TeamSnap''s developer surface includes pricing, getting-started guide, engineering blog, documentation, and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 23.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TeamSnap Domain Security
  slug: teamsnap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: teamsnap
tags:
- Sports
- Youth
- Team Management
- Software-as-a-Service
- Collaboration
website: https://teamsnap.com
---
