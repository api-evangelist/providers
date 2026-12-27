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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Describes authentication required (`client_credentials` OAuth 2) and refund requests performed by Switchfly application to 3rd party service to cancel redemption components.
  name: Switchfly Machine to Machine (OAuth2 & Refund) API
  slug: switchfly-machine-to-machine-oauth2-refund-api
- description: Switchfly OAuth 2 SSO request to 3rd party
  name: Switchfly OAuth 2 - SSO Authorize API
  slug: switchfly-oauth-2-sso-authorize-api
- description: Information about requests performed by Switchfly system to 3rd party service to fetch Loyalty profile data and redeem points from the customer account.
  name: Switchfly Shopping Flow API
  slug: switchfly-shopping-flow-api
artifact_total: 11
collections:
- collection_type: open
  name: Switchfly Loyalty Machine to Machine (OAuth2 & Refund) Machine to Machine (OAuth2 & Refund) Machine to Machine (OAuth2 & Refund) API
  slug: open-switchfly-machine-to-machine-oauth2-refund-api
- collection_type: open
  name: Switchfly Loyalty Machine to Machine (OAuth2 & Refund) Machine to Machine (OAuth2 & Refund) OAuth 2 - SSO Authorize API
  slug: open-switchfly-oauth-2-sso-authorize-api
- collection_type: open
  name: Switchfly Loyalty Machine to Machine (OAuth2 & Refund) Machine to Machine (OAuth2 & Refund) Shopping Flow API
  slug: open-switchfly-shopping-flow-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.switchfly.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.switchfly.com/
- group: other
  href: https://artifacts.apis.io/switchfly/capabilities/switchfly-capability-edges.yml
  title: Switchfly Business Capability Map
  type: CapabilityMap
  url: capabilities/switchfly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/switchfly/mcp/switchfly-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/switchfly-mcp.yml
- group: other
  href: https://artifacts.apis.io/switchfly/overlays/switchfly-loyalty-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/switchfly-loyalty-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/switchfly/security/switchfly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switchfly-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.switchfly.com/dev/api-documentation/loyalty
- group: docs
  title: ''
  type: Documentation
  url: https://www.switchfly.com/dev/api-documentation/loyalty
- group: docs
  title: ''
  type: APIReference
  url: https://www.switchfly.com/dev/api-documentation/loyalty
- group: company
  title: ''
  type: Blog
  url: https://www.switchfly.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.switchfly.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.switchfly.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.switchfly.com/contact-us
- group: agent
  href: https://artifacts.apis.io/switchfly/llms/switchfly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/switchfly-llms.txt
- group: auth
  href: https://artifacts.apis.io/switchfly/authentication/switchfly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/switchfly-authentication.yml
- group: design
  href: https://artifacts.apis.io/switchfly/conventions/switchfly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/switchfly-conventions.yml
- group: design
  href: https://artifacts.apis.io/switchfly/conformance/switchfly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/switchfly-conformance.yml
- group: design
  href: https://artifacts.apis.io/switchfly/lifecycle/switchfly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/switchfly-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/switchfly/components/switchfly-components.yml
  title: ''
  type: Components
  url: components/switchfly-components.yml
- group: build
  href: https://artifacts.apis.io/switchfly/packages/switchfly-packages.yml
  title: ''
  type: Packages
  url: packages/switchfly-packages.yml
- group: build
  href: https://artifacts.apis.io/switchfly/packages/switchfly-packages.yml
  title: ''
  type: SDKs
  url: packages/switchfly-packages.yml
- group: agent
  href: https://artifacts.apis.io/switchfly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/switchfly/privacy/switchfly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/switchfly-privacy-policy.yml
created: '2026-07-17'
description: Switchfly is a B2B travel loyalty and commerce technology company that powers white-label travel booking, dynamic packaging, and points-plus-cash redemption for airlines, financial services loyalty programs, and HR/employee-rewards platforms. Its platform connects flights, hotels, cars, and activities to loyalty currencies with real-time pricing, business rules, markups, and 24/7 traveler support, giving partners access to more than 400,000 travel options. Switchfly exposes a REST Loyalty API (v3.4, OpenAPI 3.1) for OAuth2 SSO authentication, traveler-profile retrieval, points redemption, and refunds, plus a family of embeddable travel-search and identity UI widgets with a JavaScript SDK. Headquartered in Denver, Colorado, Switchfly has operated in travel technology for more than twenty years.
image: https://www.switchfly.com/
layout: provider
modified: '2026-10-06'
name: Switchfly
nav: Providers
network: true
overview: 'Switchfly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Machine to Machine (OAuth2 & Refund) API, OAuth 2 - SSO Authorize API, and Shopping Flow API. Tagged areas include Company, Travel, Loyalty, Travel Technology, and Rewards.


  The Switchfly catalog on APIs.io includes 1 Spectral governance ruleset.


  Switchfly''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, and 17 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Switchfly API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: switchfly-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.14
  coverage:
    artifact_dirs: 25
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 52.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/switchfly/switchfly-2026-09-02T161418.png
security:
- kind: authentication
  name: Switchfly Authentication
  slug: switchfly-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Switchfly Domain Security
  slug: switchfly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: switchfly-redeem-points
  slug: switchfly-redeem-points
  url: https://artifacts.apis.io/switchfly/skills/switchfly-redeem-points.md
- name: switchfly-refund-booking
  slug: switchfly-refund-booking
  url: https://artifacts.apis.io/switchfly/skills/switchfly-refund-booking.md
slug: switchfly
tags:
- Company
- Travel
- Loyalty
- Travel Technology
- Rewards
- Booking
- Dynamic Packaging
- White Label
- Points Redemption
- Travel Commerce
- Loyalty & Incentives
website: https://www.switchfly.com/
---
