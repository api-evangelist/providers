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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OAuth 2.0-authorized REST API that lets registered third-party applications read a consenting iHealth user's connected-device data (blood pressure and user-profile resources confirmed live). Developer
  name: iHealth Open API V2
  slug: ihealth-open-api-v2
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/andon-health/security/andon-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andon-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ihealthlabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ihealthlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ihealthlabs.com/
- group: start
  title: ''
  type: SignUp
  url: https://developer.ihealthlabs.com/
- group: operate
  title: ''
  type: Support
  url: https://ihealthlabs.com/pages/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ihealthlabs.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ihealthlabs.com/policies/terms-of-service
- group: auth
  href: https://artifacts.apis.io/andon-health/authentication/andon-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/andon-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/andon-health/scopes/andon-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/andon-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/andon-health/conformance/andon-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/andon-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/andon-health/well-known/andon-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/andon-health-well-known.yml
- group: agent
  href: https://artifacts.apis.io/andon-health/mcp/andon-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/andon-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/andon-health/llms/andon-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andon-health-llms.txt
- group: other
  href: https://artifacts.apis.io/andon-health/privacy/andon-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/andon-health-privacy-policy.yml
created: '2026-07-17'
description: Andon Health Co., Ltd. is a Tianjin, China-based medical device manufacturer, best known globally through its iHealth brand and its US subsidiary iHealth Labs Inc (founded 2010). The company designs connected consumer health hardware — wireless blood pressure monitors, smart glucose monitors, pulse oximeters, body-composition scales, infrared thermometers, and at-home rapid antigen tests (COVID-19, flu, RSV) — paired with the iHealth mobile apps and the iHealth Cloud. For developers, Andon Health/iHealth publishes the iHealth Open API V2, an OAuth 2.0-authorized REST API on api.ihealthlabs.com that lets third-party applications read a consenting user's device measurements (blood pressure and user profile resources are confirmed). The corporate andonhealth.com domain is currently parked/for-sale; the live surfaces are the ihealthlabs.com storefront, cloud.ihealthlabs.com, and the iHealth Developer Portal at developer.ihealthlabs.com.
image: https://ihealthlabs.com/cdn/shop/files/iHealth_logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at ihealthlabs.com.
  name: Andon Health MCP Server
  slug: andon-health-mcp-yml
modified: '2026-07-17'
name: Andon Health
nav: Providers
network: true
overview: 'Andon Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Digital Health, and Remote Patient Monitoring.


  Andon Health''s developer surface includes documentation, signup flow, support, authentication, and 11 more developer resources.'
random_paper: 3
scopes:
- name: Andon Health Scopes
  scope_count: 4
  slug: andon-health-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.9
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andon-health/andon-health-2026-07-25T200224.png
security:
- kind: authentication
  name: Andon Health Authentication
  slug: andon-health-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Andon Health Domain Security
  slug: andon-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: andon-health
tags:
- Company
- Healthcare
- Medical Devices
- Digital Health
- Remote Patient Monitoring
- Connected Health
- IoT
- Wearables
website: https://ihealthlabs.com/
---
