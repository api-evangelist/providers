---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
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
- description: Factal's API delivers risk events verified and geolocated by Factal's editors (conflict, natural disasters, civil unrest, cyberattacks and internet outages, geopolitics, disease outbreaks) for integra
  name: Factal API
  slug: factal-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.factal.com/security/
- group: design
  href: https://artifacts.apis.io/factal/lifecycle/factal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/factal-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/factal/hosts/factal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/factal-hosts.yml
- group: build
  href: https://artifacts.apis.io/factal/integrations/factal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/factal-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.factal.com/
- group: auth
  href: https://artifacts.apis.io/factal/security/factal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/factal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/factal/security/factal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.factal.com
- group: other
  title: ''
  type: APIOverview
  url: https://www.factal.com/solutions/security-ai-safety-data/
- group: company
  title: ''
  type: About
  url: https://www.factal.com/about/
- group: company
  title: ''
  type: Blog
  url: https://blog.factal.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.factal.com/
- group: operate
  title: ''
  type: Support
  url: https://www.factal.com/contact/
- group: start
  title: ''
  type: Login
  url: https://www.factal.com/accounts/login/
- group: auth
  title: ''
  type: Security
  url: https://www.factal.com/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.factal.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.factal.com/privacy/
- group: other
  title: ''
  type: Podcast
  url: https://podcast.factal.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/factal/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/factal
coverage:
  checked: '2026-12-16'
  detail: Factal's API page (www.factal.com/solutions/security-ai-safety-data/) offers only a "Request access" / book-a-demo path; no public reference, OpenAPI or developer portal exists, and the undocumented www.factal.com/api/ answers 403 "Authentication credentials were not provided."
  evidence:
  - status: 200
    url: https://www.factal.com/solutions/security-ai-safety-data/
  - status: 403
    url: https://www.factal.com/api/
  - status: 404
    url: https://www.factal.com/openapi.json
  - status: 403
    url: https://help.factal.com/mcp
  reason: sales-gate
  state: gated
created: '2026-12-16'
description: Factal is a Seattle-based risk intelligence company, founded in 2018 by the team behind Breaking News at NBC News, that delivers verified, real-time incident and risk intelligence to corporate security, business continuity, travel safety and crisis management teams, NGOs and newsrooms. Its platform combines AI with a team of human editors to verify breaking incidents, and its Factal API and data solutions provide real-time and historical incident data for integration into security tools and AI models. Backed by Arthur Ventures.
image: https://d190gvi71yqpcu.cloudfront.net/static/images/favicon/android-icon-192x192.9937d1fcaabc.png
layout: provider
modified: '2026-12-16'
name: Factal
nav: Providers
network: true
overview: 'Factal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Risk Intelligence, Security, Incident Data, and Crisis Management.


  Factal''s developer surface includes documentation, engineering blog, support, and 17 more developer resources.'
plans:
- name: Factal Plans Pricing
  plan_count: 0
  slug: factal-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Factal Rate Limits
  slug: factal-rate-limits
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Factal Domain Security
  slug: factal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Factal Trust Center
  slug: factal-trust-center
  summary_line: SOC 2
slug: factal
tags:
- Company
- Risk Intelligence
- Security
- Incident Data
- Crisis Management
- Business Continuity
- Travel Safety
- Geopolitical Risk
website: https://www.factal.com
---
