---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Nexar Agentic Access
  operation_count: 8
  slug: nexar-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 4
apis:
- baseURL: https://external.getnexar.com
  baseurl_source: declared
  description: The CityStream™ Live Feed API V4 API from Nexar — 1 operation(s) for citystream™ live feed api v4.
  name: Nexar CityStream™ Live Feed API V4 API
  slug: nexar-citystream-live-feed-api-v4-api
- baseURL: https://external.getnexar.com
  baseurl_source: declared
  description: The Get a collection of road signs API from Nexar — 1 operation(s) for get a collection of road signs.
  name: Nexar Get a collection of road signs API
  slug: nexar-get-a-collection-of-road-signs-api
- baseURL: https://external.getnexar.com
  baseurl_source: declared
  description: The Get a collection of work zones API from Nexar — 1 operation(s) for get a collection of work zones.
  name: Nexar Get a collection of work zones API
  slug: nexar-get-a-collection-of-work-zones-api
- baseURL: https://external.getnexar.com
  baseurl_source: declared
  description: The Get a specific work zone API from Nexar — 1 operation(s) for get a specific work zone.
  name: Nexar Get a specific work zone API
  slug: nexar-get-a-specific-work-zone-api
- baseURL: https://external.getnexar.com
  baseurl_source: declared
  description: The Get the details of a specific road sign API from Nexar — 1 operation(s) for get the details of a specific road sign.
  name: Nexar Get the details of a specific road sign API
  slug: nexar-get-the-details-of-a-specific-road-sign-api
- baseURL: https://external.getnexar.com
  baseurl_source: declared
  description: The VirtualCam API API from Nexar — 3 operation(s) for virtualcam api.
  name: Nexar VirtualCam API
  slug: nexar-virtualcam-api-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/nexar/overlays/nexar-virtualcam-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexar-virtualcam-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nexar/overlays/nexar-livefeed-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexar-livefeed-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nexar/overlays/nexar-workzones-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexar-workzones-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nexar/overlays/nexar-roadinventory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexar-roadinventory-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nexar/agentic-access/nexar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nexar/security/nexar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexar-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.nexar-ai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.getnexar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.getnexar.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://developer.getnexar.com/documentation
- group: start
  title: ''
  type: SignUp
  url: https://developer.getnexar.com/signup
- group: start
  title: ''
  type: Login
  url: https://developer.getnexar.com/login
- group: operate
  title: ''
  type: Support
  url: https://help.getnexar.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nexar-ai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getnexar
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nexar-ai.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexar-ai.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.getnexar.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/nexar/well-known/nexar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexar-security.txt
- group: agent
  href: https://artifacts.apis.io/nexar/well-known/nexar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexar-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nexar/llms/nexar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexar-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexar/mcp/nexar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexar-mcp.yml
- group: build
  href: https://artifacts.apis.io/nexar/mcp/nexar-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nexar-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/nexar/authentication/nexar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nexar/scopes/nexar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nexar-scopes.yml
- group: design
  href: https://artifacts.apis.io/nexar/conventions/nexar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexar-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexar/errors/nexar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexar/lifecycle/nexar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexar-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nexar/lifecycle/nexar-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nexar-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nexar/conformance/nexar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexar-conformance.yml
- group: design
  href: https://artifacts.apis.io/nexar/data-model/nexar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexar-data-model.yml
- group: build
  href: https://artifacts.apis.io/nexar/packages/nexar-packages.yml
  title: ''
  type: Packages
  url: packages/nexar-packages.yml
- group: build
  href: https://artifacts.apis.io/nexar/cli/nexar-cli.yml
  title: ''
  type: CLI
  url: cli/nexar-cli.yml
- group: commercial
  href: https://artifacts.apis.io/nexar/plans/nexar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nexar/rate-limits/nexar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexar-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/nexar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/nexar/security/nexar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexar-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nexar/terms/nexar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexar/privacy/nexar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nexar/eligibility/nexar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nexar/ai-preferences/nexar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nexar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nexar/data-license/nexar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexar-data-license.yml
created: '2026-08-26'
description: 'Nexar is a physical-AI infrastructure company that operates one of the largest real-world video driving datasets — over 1.2 billion miles of driving captured each year by more than 350,000 connected dashcams — and turns it into training data, collision-prediction models and real-time road intelligence for autonomous-vehicle, ADAS, mapping and smart-city programs. Its developer-facing surface is the CityStream™ family of REST APIs, published as four OpenAPI 3.0.1 contracts on the Nexar Developers Portal: VirtualCam (anonymized road frames), Live Feed (real-time detections), Work Zones (curated construction-zone detections, served as WZDx and GeoJSON) and Road Inventory (curated traffic-sign and road-asset detections). All four run on a single gRPC-gateway backed host and are authorized with a bearer access token minted through Nexar''s Okta authorization server. Nexar also publishes the open-source BADAS collision-prediction model on PyPI and the `nap` platform CLI through its
  own Homebrew tap.'
image: https://cdn.prod.website-files.com/6714bce7188a12cb895149f5/68f0ac403e8da1fec926cec2_social%20sharing.png
layout: provider
mcp_servers:
- description: Remote MCP server at getnexar.com over HTTP; 1 tool listed.
  name: Nexar MCP Server
  slug: nexar-storefront
modified: '2026-08-26'
name: Nexar
nav: Providers
network: true
overview: 'Nexar publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including CityStream™ Live Feed API V4 API, Get a collection of road signs API, Get a collection of work zones API, and 3 more. Tagged areas include Company, Mapping, Geospatial, Transportation, and Computer Vision.


  The Nexar catalog on APIs.io includes 1 Spectral governance ruleset.


  Nexar''s developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, CLI, and 35 more developer resources.'
plans:
- name: Nexar Plans Pricing
  plan_count: 0
  slug: nexar-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Nexar Rate Limits
  slug: nexar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Nexar API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 2
  slug: nexar-rules
scopes:
- name: Nexar Scopes
  scope_count: 4
  slug: nexar-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.14
  coverage:
    artifact_dirs: 32
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 16.7
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nexar/nexar-2026-09-02T150745.png
security:
- kind: authentication
  name: Nexar Authentication
  slug: nexar-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nexar Domain Security
  slug: nexar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nexar Vulnerability Disclosure
  slug: nexar-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Fetch road imagery for an area (Nexar CityStream VirtualCam)
  slug: nexar-fetch-road-imagery
  url: https://artifacts.apis.io/nexar/skills/nexar-fetch-road-imagery.md
- name: Monitor work zones and consume them as WZDx
  slug: nexar-monitor-work-zones
  url: https://artifacts.apis.io/nexar/skills/nexar-monitor-work-zones.md
- name: Build a road-sign inventory from Nexar Road Inventory
  slug: nexar-road-sign-inventory
  url: https://artifacts.apis.io/nexar/skills/nexar-road-sign-inventory.md
slug: nexar
tags:
- Company
- Mapping
- Geospatial
- Transportation
- Computer Vision
- Autonomous Vehicles
- Smart Cities
- Imagery
- Road Data
- Machine Learning
website: https://www.nexar-ai.com/
---
