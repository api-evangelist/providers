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
  - sandbox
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: grpc://localhost:3343
  baseurl_source: declared
  description: 'The first-party gRPC/ProtoBuf interface Picarro publishes for external access to Picarro SAM (semiconductor airborne molecular contamination) systems. The `picarro-edge` server exposes three services '
  name: Picarro Edge — SAM FOUP gRPC API
  slug: picarro-edge-sam-foup-grpc-api
- description: The gRPC interface to the host computer underneath a Picarro SAM deployment. `platformserver` exposes NetConfig for network connectivity and Wi-Fi management, SysConfig for product/version information
  name: Picarro Platform Server API
  slug: picarro-platform-server-api
- description: The Keycloak-backed identity service that fronts the Picarro P-Cubed cloud platform. It publishes an anonymous OpenID Connect discovery document for the `picarro` realm, advertising the authorization,
  name: Picarro Identity (P-Cubed SSO)
  slug: picarro-identity-p-cubed-sso
- description: P-Cubed is Picarro's cloud data processing and storage platform. Picarro analyzers stream or batch data to it, customers interact with the results in a graphics-rich web environment, and — per Picarro
  name: Picarro P-Cubed Platform
  slug: picarro-p-cubed-platform
artifact_total: 12
asyncapis:
- description: 'Picarro Edge implements a publish/subscribe surface on top of gRPC server streaming: every service exposes a `watch(picarro.signal.Filter)` method that returns a stream of `Signal` messages, where the'
  name: Picarro Edge — SAM FOUP Signal Streams
  slug: picarro-sam-foup-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/picarro/security/picarro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picarro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.picarro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/picarro/sam-foup-public/blob/master/README.md
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/picarro/sam-foup-public/tree/master/proto
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/picarro/sam-foup-public/blob/master/README.md#getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/picarro
- group: operate
  title: ''
  type: Support
  url: https://www.picarro.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.picarro.com/support/caseform
- group: operate
  title: ''
  type: Community
  url: https://www.picarro.com/support/community
- group: company
  title: ''
  type: Blog
  url: https://www.picarro.com/company/press_releases
- group: start
  title: ''
  type: SignUp
  url: https://www.picarro.com/user/register
- group: start
  title: ''
  type: Login
  url: https://www.picarro.com/user/login
- group: commercial
  title: ''
  type: Pricing
  url: https://store.picarro.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.picarro.com/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.picarro.com/privacy_policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.picarro.com/ensuring_data_security_and_compliance
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.picarro.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.picarro.com/status/gas
- group: operate
  title: ''
  type: Contact
  url: https://www.picarro.com/company/contact_us
- group: other
  title: ''
  type: Resources
  url: https://www.picarro.com/resources/library
- group: other
  title: ''
  type: SoftwareDownloads
  url: https://www.picarro.com/software_downloads
- group: company
  title: ''
  type: Careers
  url: https://www.picarro.com/careers
- group: company
  title: ''
  type: Partners
  url: https://www.picarro.com/partners
- group: build
  href: https://artifacts.apis.io/picarro/packages/picarro-packages.yml
  title: ''
  type: Packages
  url: packages/picarro-packages.yml
- group: build
  href: https://artifacts.apis.io/picarro/packages/picarro-packages.yml
  title: ''
  type: SDKs
  url: packages/picarro-packages.yml
- group: build
  href: https://artifacts.apis.io/picarro/cli/picarro-cli.yml
  title: ''
  type: CLI
  url: cli/picarro-cli.yml
- group: start
  href: https://artifacts.apis.io/picarro/sandbox/picarro-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/picarro-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/picarro/well-known/picarro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/picarro-well-known.yml
- group: auth
  href: https://artifacts.apis.io/picarro/authentication/picarro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/picarro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/picarro/scopes/picarro-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/picarro-scopes.yml
- group: design
  href: https://artifacts.apis.io/picarro/conventions/picarro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/picarro-conventions.yml
- group: design
  href: https://artifacts.apis.io/picarro/errors/picarro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/picarro-problem-types.yml
- group: docs
  href: https://artifacts.apis.io/picarro/asyncapi/picarro-sam-foup-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/picarro-sam-foup-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/picarro/conformance/picarro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/picarro-conformance.yml
- group: design
  href: https://artifacts.apis.io/picarro/lifecycle/picarro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/picarro-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/picarro/changelog/picarro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/picarro-changelog.yml
- group: design
  href: https://artifacts.apis.io/picarro/data-model/picarro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/picarro-data-model.yml
- group: build
  href: https://artifacts.apis.io/picarro/mcp/picarro-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/picarro-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/picarro/security/picarro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/picarro-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/picarro/llms/picarro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/picarro-llms.txt
- group: agent
  href: https://artifacts.apis.io/picarro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/picarro/skills/picarro-run-foup-measurement.md
  title: Run a Picarro FOUP measurement and collect results
  type: AgentSkill
  url: skills/picarro-run-foup-measurement.md
- group: agent
  href: https://artifacts.apis.io/picarro/skills/picarro-manage-measurement-sets.md
  title: Manage Picarro measurement sets
  type: AgentSkill
  url: skills/picarro-manage-measurement-sets.md
- group: agent
  href: https://artifacts.apis.io/picarro/skills/picarro-monitor-analyzer-health.md
  title: Monitor Picarro analyzer health and FDC alerts
  type: AgentSkill
  url: skills/picarro-monitor-analyzer-health.md
- group: commercial
  href: https://artifacts.apis.io/picarro/terms/picarro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/picarro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/picarro/privacy/picarro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/picarro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/picarro/compliance/picarro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/picarro-compliance.yml
- group: other
  href: https://artifacts.apis.io/picarro/eligibility/picarro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/picarro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/picarro/data-license/picarro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/picarro-data-license.yml
created: '2026-08-02'
description: Picarro, Inc. is a Santa Clara, California company that builds high-precision gas concentration and stable-isotope analyzers based on Cavity Ring-Down Spectroscopy (CRDS), together with the cloud software and mobile platforms that turn those measurements into operational decisions. Its instruments measure more than 700 compounds — methane, ethane, CO2, N2O, ammonia, ethylene oxide, hydrogen peroxide, water isotopes and cleanroom-level airborne molecular contamination — at parts-per- billion and parts-per-trillion sensitivity. Picarro serves natural gas utilities (mobile methane leak detection and the Picarro Surveyor programme), sterilization and EtO facilities, refinery and chemical-plant fenceline monitoring, semiconductor cleanrooms and FOUP contamination control, pharmaceutical manufacturing, and atmospheric and earth-science research. The company reports 25+ years of operation, 5,000+ instruments installed in about 100 countries, and 77 patents. Its software side is P-Cubed,
  a cloud data-processing and storage platform with a customer-facing API for custom data transformation routines, a companion mobile app for field leak investigations, and — for semiconductor deployments — a publicly published gRPC/ProtoBuf interface (picarro/sam-foup-public) for external control and monitoring of Picarro Edge systems.
image: https://www.picarro.com/sites/default/files/picarro_logo.png
layout: provider
modified: '2026-08-02'
name: Picarro
nav: Providers
network: true
overview: 'Picarro is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Edge — SAM FOUP gRPC API, and 3 more. Tagged areas include Company, Gas Detection, Environmental Monitoring, Emissions, and Methane.


  The Picarro catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Picarro''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 42 more developer resources.'
random_paper: 32
scopes:
- name: Picarro Scopes
  scope_count: 9
  slug: picarro-scopes
  summary_line: 9 scopes · authorizationCode/implicit/password/clientCredentials
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 13.2
      score: 28.4
      weight: 0.15
    base: 44.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.14
  coverage:
    artifact_dirs: 29
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 4.5
    contract_quality: 44.8
    developer_ergonomics: 43.6
    discoverability: 62.5
    operational_transparency: 38.1
  previous_composite: 47.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/picarro/picarro-2026-08-17T081215.png
security:
- kind: authentication
  name: Picarro Authentication
  slug: picarro-authentication
  summary_line: openIdConnect/oauth2/saml2/none · 3 schemes
- kind: domain-security
  name: Picarro Domain Security
  slug: picarro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Picarro Trust Center
  slug: picarro-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27017, ISO/IEC 27018, SOC 2 Type 2, ISO 9001:2015
skill_count: 3
skills:
- name: Manage Picarro measurement sets
  slug: picarro-manage-measurement-sets
  url: https://artifacts.apis.io/picarro/skills/picarro-manage-measurement-sets.md
- name: Monitor Picarro analyzer health and FDC alerts
  slug: picarro-monitor-analyzer-health
  url: https://artifacts.apis.io/picarro/skills/picarro-monitor-analyzer-health.md
- name: Run a Picarro FOUP measurement and collect results
  slug: picarro-run-foup-measurement
  url: https://artifacts.apis.io/picarro/skills/picarro-run-foup-measurement.md
slug: picarro
tags:
- Company
- Gas Detection
- Environmental Monitoring
- Emissions
- Methane
- Greenhouse Gas
- Scientific Instruments
- Semiconductors
- Industrial IoT
- Sensors
- Analytics
- gRPC
website: https://www.picarro.com/
---
