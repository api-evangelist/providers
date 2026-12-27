---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenID Connect / OAuth 2.0 identity endpoints served from the Vecna Robotics partner portal host (vecnarobotics.my.site.com), a Salesforce Experience Cloud community. The discovery document at /.well-
  name: Vecna Robotics Partner Portal Identity (OpenID Connect)
  slug: partner-portal-identity
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/vecna-robotics/security/vecna-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vecna-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vecnarobotics.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/vecna-robotics_stock/
- group: company
  title: ''
  type: About
  url: https://www.vecnarobotics.com/company/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.vecnarobotics.com/resource-hub/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.vecnarobotics.com/resource-hub/feed/
- group: company
  title: ''
  type: Press
  url: https://www.vecnarobotics.com/news-and-press/
- group: company
  title: ''
  type: PressRSS
  url: https://www.vecnarobotics.com/news-and-press/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.vecnarobotics.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vecnarobotics.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vecnarobotics
- group: company
  title: ''
  type: Careers
  url: https://www.vecnarobotics.com/company/careers/
- group: company
  title: ''
  type: Partners
  url: https://www.vecnarobotics.com/partners/
- group: start
  title: ''
  type: Login
  url: https://vecnarobotics.my.site.com/partner/s/login
- group: agent
  href: https://artifacts.apis.io/vecna-robotics/llms/vecna-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vecna-robotics-llms.txt
- group: agent
  href: https://artifacts.apis.io/vecna-robotics/well-known/vecna-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vecna-robotics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vecna-robotics/authentication/vecna-robotics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vecna-robotics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vecna-robotics/scopes/vecna-robotics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vecna-robotics-scopes.yml
- group: design
  href: https://artifacts.apis.io/vecna-robotics/conformance/vecna-robotics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vecna-robotics-conformance.yml
- group: other
  href: https://artifacts.apis.io/vecna-robotics/privacy/vecna-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vecna-robotics-privacy-policy.yml
created: '2026-08-02'
description: Vecna Robotics is a Waltham, Massachusetts material-handling automation company, spun out of Vecna Technologies in 2018, that builds autonomous mobile robots (AMRs) — autonomous forklifts, pallet trucks, tuggers, conveyor and lifter platforms — together with Pivotal, its end-to-end orchestration software suite for warehouse and manufacturing operations. Pivotal spans Orchestration (real-time task allocation and routing), Autonomous Navigation (3D lidar/vision sensor fusion), Insights (analytics and KPI dashboards), Integrations (WMS / MES / ERP, barcode scanning, on-robot and remote tablet UIs, call buttons, smart I/O) and the Pivotal Command Center, a 24/7 human-in-the-loop teleoperation and remote monitoring service. Vecna sells the fleet as Robots-as-a-Service (RaaS) alongside the CaseFlow case-picking solution, and markets "flexible API integrations" into existing WMS/WES environments — but publishes no public developer portal, API reference, or machine-readable API contract
  as of this profiling pass. The only anonymous machine-readable surface found is the OpenID Connect discovery document served by its Salesforce Experience Cloud partner portal.
image: https://www.vecnarobotics.com/wp-content/uploads/2024/02/Vecna_OpenGraph_Fleet@2x.png
layout: provider
modified: '2026-08-02'
name: Vecna Robotics
nav: Providers
network: true
overview: 'Vecna Robotics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Warehouse Automation, Autonomous Mobile Robots, and Material Handling.


  Vecna Robotics'' developer surface includes engineering blog, support, authentication, and 17 more developer resources.'
random_paper: 39
scopes:
- name: Vecna Robotics Scopes
  scope_count: 36
  slug: vecna-robotics-scopes
  summary_line: 36 scopes · authorizationCode/implicit
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 18.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.42
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 20.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vecna-robotics/vecna-robotics-2026-09-02T165537.png
security:
- kind: authentication
  name: Vecna Robotics Authentication
  slug: vecna-robotics-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Vecna Robotics Domain Security
  slug: vecna-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vecna-robotics
tags:
- Company
- Robotics
- Warehouse Automation
- Autonomous Mobile Robots
- Material Handling
- Logistics
- Supply Chain
- Manufacturing
- Industrial Automation
- Robotics as a Service
website: https://www.vecnarobotics.com/
---
