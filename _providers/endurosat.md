---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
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
    cli: full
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Open source, self-hosted NestJS REST API for the ground segment of the NextGen framework. It manages users, applications and builds, sends ground commands that start, stop, schedule and update applica
  name: EnduroSat NextGen GSAF API
  slug: nextgen-gsaf-api
- description: Open source, self-hosted NestJS service that runs onboard a satellite as a facade between client applications and satellite subsystems. Clients connect over Socket.IO, with namespaces for ground, plat
  name: EnduroSat NextGen OBAF API
  slug: nextgen-obaf-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/endurosat/plans/endurosat-spacedev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/endurosat-spacedev-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/endurosat/scopes/endurosat-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/endurosat-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/endurosat/plans/endurosat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/endurosat-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/endurosat/cli/endurosat-cli.yml
  title: ''
  type: CLI
  url: cli/endurosat-cli.yml
- group: operate
  href: https://artifacts.apis.io/endurosat/changelog/endurosat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/endurosat-changelog.yml
- group: start
  href: https://artifacts.apis.io/endurosat/sandbox/endurosat-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/endurosat-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/endurosat/fp/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/endurosat/security/endurosat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/endurosat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/endurosat/authentication/endurosat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/endurosat-authentication.yml
- group: design
  href: https://artifacts.apis.io/endurosat/lifecycle/endurosat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/endurosat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/endurosat/conformance/endurosat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/endurosat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/endurosat/well-known/endurosat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/endurosat-well-known.yml
- group: other
  href: https://artifacts.apis.io/endurosat/hosts/endurosat-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/endurosat-hosts.yml
- group: build
  href: https://artifacts.apis.io/endurosat/integrations/endurosat-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/endurosat-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/endurosat/vendors/endurosat-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/endurosat-vendors.yml
- group: build
  href: https://artifacts.apis.io/endurosat/packages/endurosat-packages.yml
  title: ''
  type: SDKs
  url: packages/endurosat-packages.yml
- group: build
  href: https://artifacts.apis.io/endurosat/packages/endurosat-packages.yml
  title: ''
  type: Packages
  url: packages/endurosat-packages.yml
- group: auth
  href: https://artifacts.apis.io/endurosat/security/endurosat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endurosat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.endurosat.com
- group: company
  title: ''
  type: Blog
  url: https://www.endurosat.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/endurosat
- group: operate
  title: ''
  type: Support
  url: https://www.endurosat.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.endurosat.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.endurosat.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/endurosat/terms/endurosat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/endurosat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/endurosat/eligibility/endurosat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/endurosat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/endurosat/ai-preferences/endurosat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/endurosat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/endurosat/data-license/endurosat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/endurosat-data-license.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.endurosat.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.endurosat.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.endurosat.com/spaceops/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/endurosat/fp#readme
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/endurosat/macchiato#first-run
- group: commercial
  title: ''
  type: LicenseAgreement
  url: https://www.endurosat.com/licensing-agreement-spaceops/
- group: other
  title: ''
  type: SBOM
  url: https://github.com/endurosat/macchiato/blob/HEAD/licenses/macchiato.sbom.cyclonedx.json
- group: operate
  title: ''
  type: SupportLifetime
  url: https://github.com/endurosat/fp/blob/HEAD/SECURITY.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.endurosat.com/privacy-policy/
created: '2026-07-17'
description: EnduroSat is a satellite manufacturer and space service provider headquartered in Sofia, Bulgaria. The company builds standardized, serial-production satellite platforms, from 8U-16U CubeSats to 200-500 kg ESPA-class satellites (FRAME S, FRAME L), Starlink V2 dispenser-compatible platforms of up to 5 tons (FRAME Max) and 1-ton-class FRAME GEO geostationary satellites. Its own product timeline places FRAME S in 2026, FRAME L in 2027, FRAME Max in 2028 and FRAME GEO in 2029. EnduroSat also makes avionics, radios, antennas, power modules and solar panels, and offers an end-to-end Space Service from mission design to in-orbit operations. Its software includes SpaceOps, a cloud mission operations platform with data access through UI and API interfaces, and SpaceDev for satellite development and testing; the SpaceOps API documentation is not public. On GitHub it publishes the Function Protocol libraries, the macchiato code generator, a CubeSat Space Protocol fork and the NextGen ground
  and onboard API frameworks. Investors include Founders Fund and Google Ventures.
image: https://www.endurosat.com/wp-content/uploads/2025/01/3-We-covered-it-all-Satellite-assembly.webp
layout: provider
mcp_servers:
- description: MCP endpoint on EnduroSat's WordPress website, advertised in the site's OAuth protected resource metadata. EnduroSat publishes no documentation for it, and nothing found links it to satellites, SpaceO
  name: EnduroSat MCP Server
  slug: mcp-oauth-server
modified: '2026-12-24'
name: EnduroSat
nav: Providers
network: true
overview: 'EnduroSat is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Satellite, and Cube Sat.


  EnduroSat''s developer surface includes CLI, changelog, sandbox, authentication, engineering blog, support, pricing, and 30 more developer resources.'
plans:
- name: EnduroSat Plans Pricing
  plan_count: 2
  slug: endurosat-plans-pricing
- name: EnduroSat Spacedev Plans Pricing
  plan_count: 3
  slug: endurosat-spacedev-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: EnduroSat Rate Limits
  slug: endurosat-rate-limits
scopes:
- name: EnduroSat Scopes
  scope_count: 1
  slug: endurosat-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 15.1
      score: 51.3
      weight: 0.15
    base: 37.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.56
  coverage:
    artifact_dirs: 25
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 31.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 63.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bulgaria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.6
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/endurosat/endurosat-2026-10-11T185119.png
security:
- kind: authentication
  name: EnduroSat Authentication
  slug: endurosat-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: EnduroSat Domain Security
  slug: endurosat-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: EnduroSat Vulnerability Disclosure
  slug: endurosat-vulnerability-disclosure
  summary_line: contact published
slug: endurosat
tags:
- Company
- Aerospace
- Space
- Satellite
- Cube Sat
- Small Sat
- Nanosatellites
- Ground Station
- Space Hardware
- Satellite Manufacturing
- ESPA-class
- Geo
website: https://www.endurosat.com
---
