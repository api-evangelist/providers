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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 13.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-facing commerce surface of the Walabot DIY storefront (walabot.com, a Shopify store operated by Vayyar): unauthenticated read-only product JSON endpoints (/products/{handle}.json, /collections/{'
  name: Walabot Storefront Agent Commerce (UCP)
  slug: walabot-storefront-agent-commerce-ucp
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/vayyar-imaging/security/vayyar-imaging-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vayyar-imaging-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vayyar.com
- group: company
  title: ''
  type: Blog
  url: https://vayyar.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://api.walabot.com
- group: docs
  title: ''
  type: APIReference
  url: https://api.walabot.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vayyar
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vayyar.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://walabot.com/pages/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://walabot.com/pages/contact-us
- group: agent
  href: https://artifacts.apis.io/vayyar-imaging/llms/vayyar-imaging-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vayyar-imaging-llms.txt
- group: agent
  href: https://artifacts.apis.io/vayyar-imaging/well-known/vayyar-imaging-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vayyar-imaging-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vayyar-imaging/mcp/vayyar-imaging-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vayyar-imaging-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vayyar-imaging/authentication/vayyar-imaging-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vayyar-imaging-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vayyar-imaging/scopes/vayyar-imaging-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vayyar-imaging-scopes.yml
- group: design
  href: https://artifacts.apis.io/vayyar-imaging/conformance/vayyar-imaging-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vayyar-imaging-conformance.yml
- group: build
  href: https://artifacts.apis.io/vayyar-imaging/packages/vayyar-imaging-packages.yml
  title: ''
  type: Packages
  url: packages/vayyar-imaging-packages.yml
- group: commercial
  href: https://artifacts.apis.io/vayyar-imaging/terms/vayyar-imaging-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vayyar-imaging-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vayyar-imaging/eligibility/vayyar-imaging-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vayyar-imaging-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vayyar-imaging/data-license/vayyar-imaging-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vayyar-imaging-data-license.yml
created: '2026-07-17'
description: Vayyar Imaging is an Israeli sensor company whose 4D imaging radar-on-chip technology senses, monitors, and images people and objects without cameras. Its RF sensors power Vayyar Care touchless fall detection for elderly care, automotive in-cabin monitoring, smart buildings, public safety, robotics, and the consumer Walabot DIY in-wall imager. Vayyar's developer surface today centers on the Walabot SDK documentation (api.walabot.com) and the Walabot storefront's agent-commerce endpoints (llms.txt, UCP, and a hosted MCP endpoint on walabot.com).
image: https://vayyar.com/wp-content/uploads/2022/08/vayyar-logo.png
layout: provider
mcp_servers:
- description: 'Vayyar''s Walabot DIY storefront (walabot.com, a Shopify store) operates a live agent-commerce MCP endpoint as part of its Universal Commerce Protocol (UCP) implementation. The UCP merchant profile at '
  name: Vayyar Imaging MCP Server
  slug: walabot-storefront-ucp
modified: '2026-07-21'
name: Vayyar Imaging
nav: Providers
network: true
overview: 'Vayyar Imaging is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sensors, Radar, Imaging, and IoT.


  Vayyar Imaging''s developer surface includes engineering blog, documentation, API reference, support, authentication, and 14 more developer resources.'
random_paper: 5
scopes:
- name: Vayyar Imaging Scopes
  scope_count: 4
  slug: vayyar-imaging-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 12.1
      score: 25.2
      weight: 0.15
    base: 22.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.35
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 24.4
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vayyar-imaging/vayyar-imaging-2026-09-02T165524.png
security:
- kind: authentication
  name: Vayyar Imaging Authentication
  slug: vayyar-imaging-authentication
  summary_line: oauth2/openIdConnect/none · 1 scheme
- kind: domain-security
  name: Vayyar Imaging Domain Security
  slug: vayyar-imaging-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vayyar-imaging
tags:
- Company
- Sensors
- Radar
- Imaging
- IoT
- Healthcare
- Elderly Care
- Automotive
- Smart Home
website: https://vayyar.com
---
