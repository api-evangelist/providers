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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 36.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.leolabs.space/v1
  baseurl_source: declared
  description: LeoLabs catalog of tracked LEO objects, their measurements, states and propagations.
  name: LeoLabs Catalog API
  slug: leo-labs-catalog-api
- baseURL: https://api.leolabs.space/v1
  baseurl_source: declared
  description: LeoLabs radar instruments and their tasking.
  name: LeoLabs Instruments API
  slug: leo-labs-instruments-api
artifact_total: 12
collections:
- collection_type: open
  name: LeoLabs Platform catalog API
  slug: open-leo-labs-catalog-api
- collection_type: open
  name: LeoLabs Platform catalog instruments API
  slug: open-leo-labs-instruments-api
common:
- group: other
  href: https://artifacts.apis.io/leo-labs/overlays/leo-labs-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leo-labs-platform-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/leo-labs/security/leo-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leo-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leolabs.space/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.leolabs.space/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leolabs.space/
- group: start
  title: ''
  type: SignUp
  url: https://platform.leolabs.space/
- group: company
  title: ''
  type: Blog
  url: https://www.leolabs.space/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.leolabs.space/newsroom/feed/
- group: operate
  title: ''
  type: Support
  url: mailto:support@leolabs.space
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leolabs.space/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leolabs.space/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.leolabs.space/vulnerability-disclosure/
- group: auth
  href: https://artifacts.apis.io/leo-labs/security/leo-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leo-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leo-labs/authentication/leo-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leo-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leo-labs/scopes/leo-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leo-labs-scopes.yml
- group: agent
  href: https://artifacts.apis.io/leo-labs/well-known/leo-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leo-labs-well-known.yml
- group: build
  href: https://artifacts.apis.io/leo-labs/packages/leo-labs-packages.yml
  title: ''
  type: Packages
  url: packages/leo-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/leo-labs/packages/leo-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/leo-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/leo-labs/cli/leo-labs-cli.yml
  title: ''
  type: CLI
  url: cli/leo-labs-cli.yml
- group: agent
  href: https://artifacts.apis.io/leo-labs/mcp/leo-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/leo-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leo-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/leo-labs/llms/leo-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leo-labs-llms.txt
- group: design
  href: https://artifacts.apis.io/leo-labs/lifecycle/leo-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leo-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leo-labs/conformance/leo-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leo-labs-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/leo-labs/terms/leo-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leo-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leo-labs/privacy/leo-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leo-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leo-labs/eligibility/leo-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leo-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leo-labs/ai-preferences/leo-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leo-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leo-labs/data-license/leo-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leo-labs-data-license.yml
created: '2026-07-17'
description: LeoLabs is a commercial space situational awareness company that operates a global network of phased-array radars and a cloud analytics platform delivering what it calls Persistent Orbital Intelligence for low Earth orbit. It independently tracks more than 23,000 objects in LEO and turns those radar observations into a commercial catalog, orbital state vectors, conjunction alerts, maneuver detection, pattern-of-life analysis and launch support for satellite operators, insurers, defense and civil space agencies. Customers reach the data either through the LeoLabs Platform web interface or, as LeoLabs describes it, "a suite of full-featured RESTful APIs for ground system integration and automation at scale" — the v1 Platform API over the catalog, radar measurements, state vectors, TLEs, ephemeris propagation and radar tasking. The company is backed by Insight Partners.
image: https://leolabs.space/wp-content/uploads/2025/12/leolabs-badge-scaled.png
layout: provider
modified: '2026-07-19'
name: LeoLabs
nav: Providers
network: true
overview: 'LeoLabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Catalog API and Instruments API. Tagged areas include Company, Space, Satellite, Space Situational Awareness, and Space Traffic Management.


  The LeoLabs catalog on APIs.io includes 1 Spectral governance ruleset.


  LeoLabs'' developer surface includes documentation, signup flow, engineering blog, support, authentication, CLI, and 23 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: LeoLabs API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: leo-labs-rules
scopes:
- name: LeoLabs Scopes
  scope_count: 7
  slug: leo-labs-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.78
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 15.3
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 34.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leo-labs/leo-labs-2026-07-25T224917.png
security:
- kind: authentication
  name: LeoLabs Authentication
  slug: leo-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LeoLabs Domain Security
  slug: leo-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LeoLabs Vulnerability Disclosure
  slug: leo-labs-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: leo-labs-propagate-ephemeris
  slug: leo-labs-propagate-ephemeris
  url: https://artifacts.apis.io/leo-labs/skills/leo-labs-propagate-ephemeris.md
- name: leo-labs-task-radar
  slug: leo-labs-task-radar
  url: https://artifacts.apis.io/leo-labs/skills/leo-labs-task-radar.md
- name: leo-labs-track-object
  slug: leo-labs-track-object
  url: https://artifacts.apis.io/leo-labs/skills/leo-labs-track-object.md
slug: leo-labs
tags:
- Company
- Space
- Satellite
- Space Situational Awareness
- Space Traffic Management
- Orbital Data
- Radar
- Aerospace
- Defense
- Geospatial
website: https://www.leolabs.space/
---
