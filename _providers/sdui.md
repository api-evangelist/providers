---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
  - rate-limits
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The production JSON API behind the Sdui school-communication platform, serving the Sdui web app, the iOS/Android clients and the WebUntis messenger integration. Every resource path probed (/v1/users, '
  name: Sdui Platform API
  slug: sdui-platform-api
- description: 'A Model Context Protocol server exposed by the sdui.de WordPress site through the `mcp` REST namespace and advertised at /.well-known/oauth-protected-resource. The endpoint answers JSON-RPC over HTTP '
  name: Sdui Website MCP Server
  slug: sdui-website-mcp-server
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://sdui.de/?lang=en
- group: operate
  title: ''
  type: Support
  url: https://support.sdui.de/
- group: company
  title: ''
  type: Blog
  url: https://sdui.de/blog/?lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sdui.de/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sdui.de/privacy-policy/?lang=en
- group: start
  title: ''
  type: SignUp
  url: https://sdui.app/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sdui.de/
- group: auth
  title: ''
  type: Security
  url: https://support.sdui.de/en_US/96472-allgemeine-fragen/security-concern-what-to-do
- group: auth
  href: https://artifacts.apis.io/sdui/well-known/sdui-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sdui-security.txt
- group: agent
  href: https://artifacts.apis.io/sdui/well-known/sdui-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sdui-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sdui/security/sdui-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sdui-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sdui/security/sdui-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sdui-domain-security.yml
- group: design
  href: https://artifacts.apis.io/sdui/lifecycle/sdui-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sdui-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sdui/conformance/sdui-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sdui-conformance.yml
- group: build
  href: https://artifacts.apis.io/sdui/packages/sdui-packages.yml
  title: ''
  type: Packages
  url: packages/sdui-packages.yml
- group: agent
  href: https://artifacts.apis.io/sdui/llms/sdui-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sdui-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sdui/plans/sdui-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sdui-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sdui/rate-limits/sdui-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sdui-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sdui/terms/sdui-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sdui-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sdui/privacy/sdui-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sdui-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sdui/eligibility/sdui-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sdui-eligibility.yml
created: '2026-08-26'
description: Sdui is a Koblenz, Germany based education-technology company (Sdui GmbH, part of the Sdui Group / Seven Education) that builds GDPR-compliant digital communication, organisation and administration software for schools, preschools and school authorities across Germany, Switzerland, France and Spain. The platform spans three suites — Communication and Organisation (the Sdui messenger app, chat, video conferencing, calendar and announcements), Planning and Administration (timetabling, resource planning, an AI timetable planner and document management), and Learning and Grade Management (digital gradebook and lesson planning) — and the group also operates the Pupil, Additio, Konecto, Fox Education and OSS Messenger brands. Sdui runs a production JSON API at https://api.sdui.app/v1 that powers its own web and mobile clients and its WebUntis messenger integration, but it publishes no public developer portal, API reference or machine-readable specification; integration access is arranged
  through the partner and sales channel.
image: https://sdui.de/wp-content/uploads/2024/02/Sdui-Gruppe-Logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at sdui.de requiring OAuth.
  name: Sdui Website MCP Server
  slug: sdui-website-mcp-server
modified: '2026-08-26'
name: Sdui
nav: Providers
network: true
overview: 'Sdui is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Schools, and Communications.


  Sdui''s developer surface includes support, engineering blog, signup flow, and 18 more developer resources.'
plans:
- name: Sdui Plans Pricing
  plan_count: 0
  slug: sdui-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Sdui Rate Limits
  slug: sdui-rate-limits
scopes:
- name: Sdui Scopes
  scope_count: 1
  slug: sdui-scopes
  summary_line: 1 scope · authorization_code
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 18.4
      score: 40.2
      weight: 0.15
    base: 22.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.64
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 78.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 25.6
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sdui/sdui-2026-09-02T154629.png
security:
- kind: authentication
  name: Sdui Authentication
  slug: sdui-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Sdui Domain Security
  slug: sdui-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sdui Vulnerability Disclosure
  slug: sdui-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sdui
tags:
- Company
- Education
- EdTech
- Schools
- Communications
- Messaging
- Timetabling
- Grade Management
- Germany
- GDPR
website: https://sdui.de/?lang=en
---
