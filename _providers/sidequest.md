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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 23.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sidequestvr.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Apps API from SideQuest — 1 operation(s) for apps.
  name: SideQuest Apps API
  slug: sidequest-apps-api
- baseURL: https://api.sidequestvr.com
  baseurl_source: declared
  description: The Developers API from SideQuest — 1 operation(s) for developers.
  name: SideQuest Developers API
  slug: sidequest-developers-api
- baseURL: https://api.sidequestvr.com
  baseurl_source: declared
  description: The Users API from SideQuest — 2 operation(s) for users.
  name: SideQuest Users API
  slug: sidequest-users-api
- baseURL: https://api.sidequestvr.com
  baseurl_source: declared
  description: The UsersApps API from SideQuest — 1 operation(s) for usersapps.
  name: SideQuest UsersApps API
  slug: sidequest-usersapps-api
- baseURL: https://api.sidequestvr.com
  baseurl_source: declared
  description: The OAuth2 API from SideQuest — 3 operation(s) for oauth2.
  name: SideQuest O Auth2 API
  slug: sidequest-oauth2-api
artifact_total: 16
collections:
- collection_type: open
  name: SideQuest Apps API
  slug: open-sidequest-apps-api
- collection_type: open
  name: SideQuest Apps Developers API
  slug: open-sidequest-developers-api
- collection_type: open
  name: SideQuest Apps OAuth2 API
  slug: open-sidequest-oauth2-api
- collection_type: open
  name: SideQuest Apps Users API
  slug: open-sidequest-users-api
- collection_type: open
  name: SideQuest Apps UsersApps API
  slug: open-sidequest-usersapps-api
common:
- group: company
  title: ''
  type: Blog
  url: https://sidequestvr.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.sidequestvr.com/
- group: docs
  href: https://artifacts.apis.io/sidequest/openapi/_original/sidequest-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/sidequest-openapi.json
- group: auth
  href: https://artifacts.apis.io/sidequest/authentication/sidequest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sidequest-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sidequest/scopes/sidequest-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sidequest-scopes.yml
- group: design
  href: https://artifacts.apis.io/sidequest/conventions/sidequest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sidequest-conventions.yml
- group: design
  href: https://artifacts.apis.io/sidequest/errors/sidequest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sidequest-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sidequest/lifecycle/sidequest-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sidequest-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sidequest/conformance/sidequest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sidequest-conformance.yml
- group: design
  href: https://artifacts.apis.io/sidequest/data-model/sidequest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sidequest-data-model.yml
- group: other
  href: https://artifacts.apis.io/sidequest/overlays/sidequest-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sidequest-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sidequest/mcp/sidequest-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sidequest-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sidequest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sidequest/llms/sidequest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sidequest-llms.txt
- group: build
  href: https://artifacts.apis.io/sidequest/packages/sidequest-packages.yml
  title: ''
  type: Packages
  url: packages/sidequest-packages.yml
- group: auth
  href: https://artifacts.apis.io/sidequest/security/sidequest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sidequest-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.sidequestvr.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sidequestvr.com/developers
created: '2026-07-17'
description: SideQuest is a VR content-discovery platform and independent app store for Meta Quest, PCVR, Pico, Magic Leap and WebXR headsets — the home of sideload-only, early-access and indie VR apps and games, plus tools to help users get more from their VR headset. SideQuest operates a public REST API (api.sidequestvr.com) for browsing the app catalog and reading user profiles and achievements, secured with OAuth 2.0 bearer tokens and a device-style short-code login. Backed by GV.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sidequest.png
layout: provider
modified: '2026-10-06'
name: SideQuest
nav: Providers
network: true
overview: 'SideQuest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Apps API, Developers API, Users API, and 2 more. Tagged areas include Company, Consumer, Virtual Reality, Extended Reality, and Gaming.


  The SideQuest catalog on APIs.io includes 1 Spectral governance ruleset.


  SideQuest''s developer surface includes engineering blog, authentication, documentation, and 15 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SideQuest API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 2
  slug: sidequest-rules
scopes:
- name: SideQuest Scopes
  scope_count: 13
  slug: sidequest-scopes
  summary_line: 13 scopes
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.8
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 51.1
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 28.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sidequest/sidequest-2026-09-02T155400.png
security:
- kind: authentication
  name: SideQuest Authentication
  slug: sidequest-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SideQuest Domain Security
  slug: sidequest-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Log a user in and read their app achievements
  slug: sidequest-login-and-read-achievements
  url: https://artifacts.apis.io/sidequest/skills/sidequest-login-and-read-achievements.md
- name: Search the SideQuest VR app catalog
  slug: sidequest-search-vr-apps
  url: https://artifacts.apis.io/sidequest/skills/sidequest-search-vr-apps.md
slug: sidequest
tags:
- Company
- Consumer
- Virtual Reality
- Extended Reality
- Gaming
- App Store
- Developers
website: https://www.sidequestvr.com/
---
