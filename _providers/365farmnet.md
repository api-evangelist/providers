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
    mcp_server: documented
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
  score: 3.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API documented at the developer portal
  name: 365FarmNet API
  slug: 365farmnet-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/365farmnet/authentication/365farmnet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/365farmnet-authentication.yml
- group: agent
  href: https://artifacts.apis.io/365farmnet/mcp/365farmnet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/365farmnet-mcp.yml
- group: other
  href: https://artifacts.apis.io/365farmnet/hosts/365farmnet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/365farmnet-hosts.yml
- group: build
  href: https://artifacts.apis.io/365farmnet/packages/365farmnet-packages.yml
  title: ''
  type: SDKs
  url: packages/365farmnet-packages.yml
- group: build
  href: https://artifacts.apis.io/365farmnet/packages/365farmnet-packages.yml
  title: ''
  type: Packages
  url: packages/365farmnet-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.365farmnet.com/de/support/seminare-fuer-landwirte/
- group: start
  title: ''
  type: Login
  url: https://app.365farmnet.com/signon/de/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.365farmnet.com/site/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.365farmnet.com/site/overview/swagger/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.365farmnet.com/site/onboarding/onboarding/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/365farmnet
- group: auth
  href: https://artifacts.apis.io/365farmnet/security/365farmnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/365farmnet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.365farmnet.com
- group: docs
  title: ''
  type: Documentation
  url: https://portal-help.365farmnet.com/start/?lang=de-de
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.365farmnet.com/de/datenschutz
- group: other
  title: ''
  type: Imprint
  url: https://www.365farmnet.com/de/impressum
created: '2026-11-29'
description: 365FarmNet provides digital solutions for modern agriculture, offering farm management software that integrates data collection, machinery monitoring, and operational analytics. The platform enables farmers to digitize field operations, track equipment, manage crops, and ensure compliance with data protection regulations. With features like real‑time monitoring, data export, and migration tools, 365FarmNet supports the transition to CLAAS connect and helps agricultural businesses maintain productivity during system changes.
image: https://www.365farmnet.com/wp-content/uploads/2021/06/02_MZ_365FN_color-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.365farmnet.com.
  name: 365FarmNet MCP Server
  slug: 365farmnet-mcp-yml
modified: '2026-11-29'
name: 365FarmNet
nav: Providers
network: true
overview: '365FarmNet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Farm Management, Software, Data Analytics, and Compliance.


  365FarmNet''s developer surface includes authentication, support, API reference, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 16.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 60.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/365farmnet/365farmnet-2026-12-08T090501.png
security:
- kind: authentication
  name: 365FarmNet Authentication
  slug: 365farmnet-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: 365FarmNet Domain Security
  slug: 365farmnet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 365farmnet
tags:
- Agriculture
- Farm Management
- Software
- Data Analytics
- Compliance
website: https://www.365farmnet.com
---
