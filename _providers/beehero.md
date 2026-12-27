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
    agentic_access: derived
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: BeeHero Agentic Access
  operation_count: 12
  slug: beehero-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://backend.beehero.io/external
  baseurl_source: declared
  description: Get audio files from sensors
  name: BeeHero Audio API
  slug: beehero-audio-api
- baseURL: https://backend.beehero.io/external
  baseurl_source: declared
  description: Login to BeeHero API
  name: BeeHero Auth API
  slug: beehero-auth-api
- baseURL: https://backend.beehero.io/external
  baseurl_source: declared
  description: Get gateways sample data
  name: BeeHero Gateways API
  slug: beehero-gateways-api
- baseURL: https://backend.beehero.io/external
  baseurl_source: declared
  description: Get sensors sample data
  name: BeeHero Sensors API
  slug: beehero-sensors-api
artifact_total: 17
collections:
- collection_type: open
  name: BeeHero API Documentation Audio API
  slug: open-beehero-audio-api
- collection_type: open
  name: BeeHero API Documentation Auth API
  slug: open-beehero-auth-api
- collection_type: open
  name: BeeHero API Documentation Gateways API
  slug: open-beehero-gateways-api
- collection_type: open
  name: BeeHero API Documentation Sensors API
  slug: open-beehero-sensors-api
common:
- group: agent
  href: https://artifacts.apis.io/beehero/agentic-access/beehero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beehero-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/beehero/security/beehero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beehero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beehero/authentication/beehero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beehero-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.beehero.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beehero.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.beehero.io/
- group: company
  title: ''
  type: Blog
  url: https://www.beehero.io/the-buzz
- group: operate
  title: ''
  type: Support
  url: https://www.beehero.io/contact-us
- group: start
  title: ''
  type: Login
  url: https://accounts.beehero.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beehero.io/legals
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beehero.io/privacy-policy
- group: docs
  href: https://artifacts.apis.io/beehero/openapi/_original/beehero-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/beehero-openapi-original.yml
- group: other
  href: https://artifacts.apis.io/beehero/overlays/beehero-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beehero-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/beehero/mcp/beehero-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beehero-mcp.yml
- group: build
  href: https://artifacts.apis.io/beehero/mcp/beehero-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/beehero-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/beehero/packages/beehero-packages.yml
  title: ''
  type: Packages
  url: packages/beehero-packages.yml
- group: agent
  href: https://artifacts.apis.io/beehero/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/beehero/llms/beehero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beehero-llms.txt
- group: design
  href: https://artifacts.apis.io/beehero/conventions/beehero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beehero-conventions.yml
- group: design
  href: https://artifacts.apis.io/beehero/errors/beehero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beehero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beehero/data-model/beehero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beehero-data-model.yml
- group: design
  href: https://artifacts.apis.io/beehero/lifecycle/beehero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beehero-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/beehero/conformance/beehero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beehero-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/beehero/terms/beehero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beehero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beehero/privacy/beehero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beehero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beehero/eligibility/beehero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beehero-eligibility.yml
created: '2026-08-02'
description: BeeHero is a precision-pollination company that instruments commercial beehives and crop fields with low-cost IoT sensors, then turns the resulting acoustic, temperature, humidity and bee-activity data into pollination analytics for growers, beekeepers and agribusinesses. Founded in 2017 by Omer Davidi, Itai Kanot and Yuval Regev, with operations in California and Tel Aviv, it runs an in-hive Precision-Pollination-as-a-Service offering and an in-field Pollination Insight Platform (PIP) across crops including almonds, apples, avocados, blueberries, canola, cherries, carrot and onion seed, cucurbits and macadamia. BeeHero exposes a bearer-token REST API at backend.beehero.io/external — documented with Swagger UI at docs.beehero.io — for sensor samples, in-hive audio samples and gateway configuration, and publishes an official BeeHero MCP server to npm for agent access to its platform entities (groups, farms, orchards, yards, gateways, sensors, inspections, experiments).
image: https://cdn.prod.website-files.com/66e1eedeb9c7b4bebe0ed8f2/66e1fc3a9a94b85ef4c2e341_BeeHero_Logo_Horizontal_Black.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 11 tools listed.
  name: BeeHero MCP Server
  slug: beehero
modified: '2026-08-02'
name: BeeHero
nav: Providers
network: true
overview: 'BeeHero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Audio API, Auth API, Gateways API, and 1 more. Tagged areas include Company, Agriculture, AgTech, Pollination, and Beekeeping.


  The BeeHero catalog on APIs.io includes 1 Spectral governance ruleset.


  BeeHero''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 21 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: BeeHero API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 3
  slug: beehero-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.24
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 63.7
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/beehero/beehero-2026-08-07T162253.png
security:
- kind: authentication
  name: BeeHero Authentication
  slug: beehero-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BeeHero Domain Security
  slug: beehero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Inspect and configure a BeeHero gateway
  slug: beehero-configure-gateway
  url: https://artifacts.apis.io/beehero/skills/beehero-configure-gateway.md
- name: Pull BeeHero in-hive audio samples
  slug: beehero-pull-in-hive-audio
  url: https://artifacts.apis.io/beehero/skills/beehero-pull-in-hive-audio.md
- name: Query BeeHero platform entities over MCP
  slug: beehero-query-platform-entities-mcp
  url: https://artifacts.apis.io/beehero/skills/beehero-query-platform-entities-mcp.md
- name: Read BeeHero hive telemetry
  slug: beehero-read-hive-telemetry
  url: https://artifacts.apis.io/beehero/skills/beehero-read-hive-telemetry.md
slug: beehero
tags:
- Company
- Agriculture
- AgTech
- Pollination
- Beekeeping
- Precision Agriculture
- IoT
- Sensors
- Environmental Data
- MCP
- Agent-Native
website: https://www.beehero.io/
---
