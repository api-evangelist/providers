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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: paginated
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
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Renesas Agentic Access
  operation_count: 18
  slug: renesas-agentic-access
  summary_line: 18 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.renesas.com/web-data/v1
  baseurl_source: declared
  description: Endpoints for retrieving boards and kits.
  name: Renesas Board & Kit API
  slug: renesas-board-kit-api
- baseURL: https://api.renesas.com/web-data/v1
  baseurl_source: declared
  description: Endpoint for retrieving documents.
  name: Renesas Document API
  slug: renesas-document-api
- baseURL: https://api.renesas.com/web-data/v1
  baseurl_source: declared
  description: Endpoints for retrieving packages.
  name: Renesas Package API
  slug: renesas-package-api
- baseURL: https://api.renesas.com/web-data/v1
  baseurl_source: declared
  description: Endpoints for retrieving products.
  name: Renesas Product API
  slug: renesas-product-api
- baseURL: https://api.renesas.com/web-data/v1
  baseurl_source: declared
  description: Endpoints for retrieving product parts.
  name: Renesas Product Part API
  slug: renesas-product-part-api
- baseURL: https://api.renesas.com/web-data/v1
  baseurl_source: declared
  description: Endpoints for retrieving software tools.
  name: Renesas Software Tool API
  slug: renesas-software-tool-api
artifact_total: 20
collections:
- collection_type: open
  name: Renesas Web Data Board & Kit API
  slug: open-renesas-board-kit-api
- collection_type: open
  name: Renesas Web Data Board & Kit Document API
  slug: open-renesas-document-api
- collection_type: open
  name: Renesas Web Data Board & Kit Package API
  slug: open-renesas-package-api
- collection_type: open
  name: Renesas Web Data Board & Kit Product API
  slug: open-renesas-product-api
- collection_type: open
  name: Renesas Web Data Board & Kit Product Part API
  slug: open-renesas-product-part-api
- collection_type: open
  name: Renesas Web Data Board & Kit Software Tool API
  slug: open-renesas-software-tool-api
common:
- group: other
  href: https://artifacts.apis.io/renesas/capabilities/renesas-capability-edges.yml
  title: Renesas Business Capability Map
  type: CapabilityMap
  url: capabilities/renesas-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/renesas/agentic-access/renesas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/renesas-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.renesas.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.renesas.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.renesas.com/docs/web-data-api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.renesas.com/docs/web-data-api/apis/web-data
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.renesas.com/docs/web-data-api/guides/quickstart
- group: auth
  href: https://artifacts.apis.io/renesas/authentication/renesas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/renesas-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://www.renesas.com/en/support
- group: company
  title: ''
  type: Blog
  url: https://www.renesas.com/en/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/renesas
- group: start
  title: ''
  type: SignUp
  url: https://www.renesas.com/en/form/web-data-api-access-request
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.renesas.com/legal-notices
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.renesas.com/privacy
- group: docs
  href: https://artifacts.apis.io/renesas/openapi/_original/renesas-web-data-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/renesas-web-data-openapi-original.yml
- group: other
  href: https://artifacts.apis.io/renesas/overlays/renesas-web-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/renesas-web-data-overlay.yaml
- group: build
  href: https://artifacts.apis.io/renesas/openapi/_original/renesas-web-data-openapi-original.yml
  title: ''
  type: Examples
  url: openapi/_original/renesas-web-data-openapi-original.yml
- group: agent
  href: https://artifacts.apis.io/renesas/mcp/renesas-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/renesas-mcp.yml
- group: agent
  href: https://artifacts.apis.io/renesas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/renesas/llms/renesas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renesas-llms.txt
- group: agent
  href: https://artifacts.apis.io/renesas/well-known/renesas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/renesas-well-known.yml
- group: design
  href: https://artifacts.apis.io/renesas/errors/renesas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/renesas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/renesas/conventions/renesas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/renesas-conventions.yml
- group: design
  href: https://artifacts.apis.io/renesas/data-model/renesas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/renesas-data-model.yml
- group: design
  href: https://artifacts.apis.io/renesas/lifecycle/renesas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/renesas-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/renesas/changelog/renesas-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/renesas-changelog.yml
- group: start
  href: https://artifacts.apis.io/renesas/sandbox/renesas-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/renesas-sandbox.yml
- group: design
  href: https://artifacts.apis.io/renesas/conformance/renesas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/renesas-conformance.yml
- group: auth
  href: https://artifacts.apis.io/renesas/security/renesas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renesas-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/renesas/terms/renesas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/renesas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/renesas/privacy/renesas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/renesas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/renesas/eligibility/renesas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/renesas-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/renesas/data-license/renesas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/renesas-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/renesas/renesas-skills
created: '2026-07-17'
description: 'Renesas Electronics Corporation (TYO: 6723) is a global semiconductor manufacturer producing microcontrollers and microprocessors (RA, RX, RL78, RH850, RZ, Synergy families), analog, power, sensor, timing, connectivity, and memory products for automotive, industrial, infrastructure, and consumer electronics applications. On the developer side Renesas operates a public developer portal at developer.renesas.com whose flagship programmable interface is the Renesas Web Data API — a REST API that lets approved partners and integrators retrieve Renesas product metadata (products, product parts, documents, boards & kits, packages, and software tools) in real time instead of relying on manual CSV downloads or periodic feed refreshes. The API is documented on a Redocly Realm site, ships an OpenAPI 3.0.0 description, an auto-generated Model Context Protocol (MCP) server, a browser Try-It console, and a semantic-versioned changelog.'
image: https://www.renesas.com/themes/kachow/images/renesas-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at developer.renesas.com over HTTP; 6 tools listed.
  name: Renesas Web Data API docs MCP
  slug: renesas-web-data-api-docs-mcp
modified: '2026-07-20'
name: Renesas
nav: Providers
network: true
overview: 'Renesas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Board & Kit API, Document API, Package API, and 3 more. Tagged areas include Company, Semiconductors, Microcontrollers, Electronics, and Hardware.


  The Renesas catalog on APIs.io includes 1 Spectral governance ruleset.


  Renesas'' developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 27 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Renesas API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 2
  slug: renesas-rules
score:
  band: developing
  composite: 46.4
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
    base: 46.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.37
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 53.6
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 46.4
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/renesas/renesas-2026-08-17T081518.png
security:
- kind: authentication
  name: Renesas Authentication
  slug: renesas-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Renesas Domain Security
  slug: renesas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Cross-reference competitor parts to Renesas replacements
  slug: renesas-cross-reference
  url: https://artifacts.apis.io/renesas/skills/renesas-cross-reference.md
- name: Retrieve Renesas product documents
  slug: renesas-documents
  url: https://artifacts.apis.io/renesas/skills/renesas-documents.md
- name: Find and parametrically filter Renesas product parts
  slug: renesas-find-parts
  url: https://artifacts.apis.io/renesas/skills/renesas-find-parts.md
slug: renesas
tags:
- Company
- Semiconductors
- Microcontrollers
- Electronics
- Hardware
- Product Data
- Automotive
- Industrial
- Embedded
- Developer Tools
website: https://www.renesas.com
---
