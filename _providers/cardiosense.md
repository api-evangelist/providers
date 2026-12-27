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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live Model Context Protocol endpoint served from the Cardiosense corporate host. It is a WordPress MCP Adapter deployment over the website's content and abilities rather than a product API for the C
  name: Cardiosense MCP Server
  slug: cardiosense-mcp-server
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/cardiosense/security/cardiosense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardiosense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardiosense.com/
- group: company
  title: ''
  type: About
  url: https://cardiosense.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://cardiosense.com/companynews/
- group: company
  title: ''
  type: BlogRSS
  url: https://cardiosense.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardiosense.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cardiosense
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cardiosense
- group: company
  title: ''
  type: Twitter
  url: https://x.com/cardiosenseinc
- group: other
  title: ''
  type: Publications
  url: https://cardiosense.com/publications/
- group: other
  title: ''
  type: Regulatory
  url: https://cardiosense.com/regulatory/
- group: agent
  href: https://artifacts.apis.io/cardiosense/llms/cardiosense-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardiosense-llms.txt
- group: agent
  href: https://artifacts.apis.io/cardiosense/well-known/cardiosense-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardiosense-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cardiosense/mcp/cardiosense-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cardiosense-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cardiosense/authentication/cardiosense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardiosense-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cardiosense/scopes/cardiosense-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cardiosense-scopes.yml
- group: design
  href: https://artifacts.apis.io/cardiosense/conformance/cardiosense-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardiosense-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cardiosense/conformance/cardiosense-conformance.yml
  title: ''
  type: Compliance
  url: conformance/cardiosense-conformance.yml
- group: other
  href: https://artifacts.apis.io/cardiosense/agentic-access/cardiosense-robots.txt
  title: ''
  type: RobotsTxt
  url: agentic-access/cardiosense-robots.txt
- group: other
  href: https://artifacts.apis.io/cardiosense/privacy/cardiosense-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardiosense-privacy-policy.yml
created: '2026-08-09'
description: Cardiosense, Inc. is a Chicago-based medical technology company developing AI-powered, noninvasive cardiac hemodynamic monitoring for heart failure care. Its CardioTag device is a wearable chest biosensor that captures seismocardiographic (SCG), electrocardiographic (ECG) and photoplethysmographic (PPG) signals, and its PCWP Analysis Software is a standalone AI software-as-a-medical-device that estimates Pulmonary Capillary Wedge Pressure from those signals without right heart catheterization or an implantable sensor. Both are authorized by the FDA as Class II medical devices, and the company received an FDA De Novo classification. Cardiosense publishes no developer program, SDK or API specification; its only machine-readable surfaces are an authored llms.txt, an extended AI-context document, an explicit AI-crawler allowance in robots.txt, and an OAuth-protected Model Context Protocol server on its own host.
image: https://cardiosense.com/wp-content/themes/hello-elementor-child/assets/images/social_1200.png
layout: provider
mcp_servers:
- description: 'Cardiosense serves a live Model Context Protocol server from its own primary host. It is not a product API: Cardiosense sells an FDA-cleared Class II cardiac monitoring device, not a developer platfor'
  name: Cardiosense MCP Server
  slug: cardiosense-mcp-yml
modified: '2026-08-09'
name: Cardiosense
nav: Providers
network: true
overview: 'Cardiosense is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Medical Devices, and Cardiology.


  Cardiosense''s developer surface includes engineering blog, authentication, and 18 more developer resources.'
random_paper: 8
scopes:
- name: Cardiosense Scopes
  scope_count: 1
  slug: cardiosense-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 12.1
      score: 22.8
      weight: 0.15
    base: 16.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.53
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.5
  provenance:
    agentic_access: first-party
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardiosense/cardiosense-2026-09-02T145015.png
security:
- kind: authentication
  name: Cardiosense Authentication
  slug: cardiosense-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cardiosense Domain Security
  slug: cardiosense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cardiosense
tags:
- Company
- Health
- Digital Health
- Medical Devices
- Cardiology
- Heart Failure
- Remote Patient Monitoring
- Wearables
- Artificial Intelligence
- Machine Learning
- MCP
website: https://cardiosense.com/
---
