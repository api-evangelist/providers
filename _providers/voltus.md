---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: Voltus Agentic Access
  operation_count: 10
  slug: voltus-agentic-access
  summary_line: 10 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Standards-based alternative to the REST dispatch integration. Voltus states it "supports OpenADR2.0a via Simple HTTP (PULL)" and that "Voltus provides a VTN, and our partners run one or more VENs". Pa
  name: Voltus OpenADR 2.0a VTN
  slug: voltus-openadr-vtn
- baseURL: https://api.voltus.co/2022-04-15
  baseurl_source: declared
  description: The Dispatches API from Voltus — 2 operation(s) for dispatches.
  name: Voltus Dispatches API
  phrasing_intents:
  - id: voltus#post-dispatch
    intent: Create a test dispatch
    question: How do I create a test dispatch for a program?
  - id: voltus#get-dispatches
    intent: List recent dispatch events
    question: Which dispatches has Voltus sent me in the last 24 hours?
  - id: voltus#get-dispatch
    intent: Get a dispatch
    question: How do I check the status of one dispatch?
  phrasing_ops: 3
  slug: voltus-dispatches-api
- baseURL: https://api.voltus.co/2022-04-15
  baseurl_source: declared
  description: The Sites API from Voltus — 1 operation(s) for sites.
  name: Voltus Sites API
  phrasing_intents:
  - id: voltus#get-sites
    intent: List all my Voltus sites
    question: Which sites are visible to my Voltus API key?
  phrasing_ops: 1
  slug: voltus-sites-api
- baseURL: https://api.voltus.co/2022-04-15
  baseurl_source: declared
  description: The Telemetry API from Voltus — 3 operation(s) for telemetry.
  name: Voltus Telemetry API
  phrasing_intents:
  - id: voltus#post-telemetry
    intent: Submit meter telemetry data
    question: How do I send energy usage telemetry from meters in bulk?
  - id: voltus#post-controllable-load
    intent: Report controllable load
    question: How do I report the kW of equipment my software is currently controlling?
  - id: voltus#get-telemetry-kw
    intent: Get energy usage readings
    question: How much energy did a site use over a period?
  phrasing_ops: 3
  slug: voltus-telemetry-api
- baseURL: https://api.voltus.co/2022-04-15
  baseurl_source: declared
  description: The Webhooks API from Voltus — 2 operation(s) for webhooks.
  name: Voltus Webhooks API
  phrasing_intents:
  - id: voltus#get-webhooks
    intent: List all my webhooks
    question: Which webhooks have I registered on Voltus?
  - id: voltus#post-webhook
    intent: Create a webhook
    question: How do I get notified when a dispatch is created or updated?
  - id: voltus#delete-webhook
    intent: Delete a webhook
    question: How do I permanently remove a webhook?
  phrasing_ops: 3
  slug: voltus-webhooks-api
arazzos:
- description: 'The core Voltus demand-response loop: resolve your enrolled sites, poll for dispatches, then read the individual dispatch to drive per-site curtailment commitments. Runs end-to-end against the public '
  name: Poll Voltus dispatches and curtail enrolled sites
  slug: voltus-poll-dispatches-and-curtail
- description: 'Move from polling to push: register an HTTPS callback for dispatch.create and dispatch.update, confirm it is listed, then remove it. Delete is permanent.'
  name: Register a Voltus dispatch webhook and verify it
  slug: voltus-register-webhook-and-verify
- description: Submit interval telemetry and controllable load for an enrolled site, then read interval kW back within Voltus's documented limits (10 sites, 90 days, 10,000 points per site).
  name: Report Voltus telemetry and read it back
  slug: voltus-report-and-read-telemetry
artifact_total: 23
asyncapis:
- description: ''
  name: Voltus Webhooks
  slug: voltus-webhooks
collections:
- collection_type: open
  name: Voltus API Reference
  slug: open-voltus
common:
- group: other
  href: https://artifacts.apis.io/voltus/capabilities/voltus-capability-edges.yml
  title: Voltus Business Capability Map
  type: CapabilityMap
  url: capabilities/voltus-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/voltus/skills/voltus-dispatch-integration.md
  title: ''
  type: AgentSkill
  url: skills/voltus-dispatch-integration.md
- group: agent
  href: https://artifacts.apis.io/voltus/skills/voltus-telemetry-reporting.md
  title: ''
  type: AgentSkill
  url: skills/voltus-telemetry-reporting.md
- group: agent
  href: https://artifacts.apis.io/voltus/skills/voltus-webhook-dispatch-listener.md
  title: ''
  type: AgentSkill
  url: skills/voltus-webhook-dispatch-listener.md
- group: agent
  href: https://artifacts.apis.io/voltus/mcp/voltus-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/voltus-mcp.yml
- group: agent
  href: https://artifacts.apis.io/voltus/agentic-access/voltus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voltus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/voltus/security/voltus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voltus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/voltus/authentication/voltus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voltus-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.voltus.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.voltus.co/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://api.voltus.co/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.voltus.co/docs/openapi/voltus-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://api.voltus.co/docs/tutorials/first-api-request-get-sites
- group: learn
  title: ''
  type: Tutorials
  url: https://api.voltus.co/docs/tutorials/
- group: start
  title: ''
  type: Sandbox
  url: https://api.voltus.co/docs/concepts/public-credentials
- group: auth
  title: ''
  type: Authentication
  url: https://api.voltus.co/docs/openapi/voltus-api-reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.voltus.co/docs/changelog
- group: operate
  title: ''
  type: Support
  url: mailto:api-support@voltus.co
- group: company
  title: ''
  type: Blog
  url: https://www.voltus.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voltus.co/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voltus.co/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voltus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voltus-inc./
- group: docs
  href: https://artifacts.apis.io/voltus/openapi/_original/voltus-openapi.yml
  title: Voltus API (harvested from the developer portal build)
  type: OpenAPI
  url: openapi/_original/voltus-openapi.yml
- group: other
  href: https://artifacts.apis.io/voltus/overlays/voltus-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/voltus-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/voltus/examples/voltus-examples.yml
  title: ''
  type: Examples
  url: examples/voltus-examples.yml
- group: design
  href: https://artifacts.apis.io/voltus/conventions/voltus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voltus-conventions.yml
- group: design
  href: https://artifacts.apis.io/voltus/errors/voltus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voltus-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/voltus/rate-limits/voltus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voltus-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/voltus/sandbox/voltus-sandbox.yml
  title: Sandbox and test-data profile
  type: Sandbox
  url: sandbox/voltus-sandbox.yml
- group: design
  href: https://artifacts.apis.io/voltus/lifecycle/voltus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voltus-lifecycle.yml
- group: operate
  title: Published deprecation notice (drop_by superseded by commitment)
  type: Deprecation
  url: https://api.voltus.co/docs/changelog/deprecated-field-drop-by
- group: operate
  href: https://artifacts.apis.io/voltus/changelog/voltus-changelog.yml
  title: Structured changelog
  type: ChangeLog
  url: changelog/voltus-changelog.yml
- group: design
  href: https://artifacts.apis.io/voltus/conformance/voltus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voltus-conformance.yml
- group: design
  href: https://artifacts.apis.io/voltus/asyncapi/voltus-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/voltus-webhooks.yml
- group: design
  href: https://artifacts.apis.io/voltus/data-model/voltus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voltus-data-model.yml
- group: build
  href: https://artifacts.apis.io/voltus/packages/voltus-packages.yml
  title: ''
  type: Packages
  url: packages/voltus-packages.yml
- group: agent
  href: https://artifacts.apis.io/voltus/llms/voltus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voltus-llms.txt
- group: agent
  href: https://artifacts.apis.io/voltus/skills/_index.yml
  title: Voltus agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voltus/arazzo/_index.yml
  title: Voltus workflow catalog
  type: Arazzo
  url: arazzo/_index.yml
- group: build
  title: Voltus API examples (Python)
  type: SourceCode
  url: https://github.com/voltusdev/voltus-api-examples
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voltusdev
- group: start
  title: Cash Dash customer portal
  type: Login
  url: https://cashdash.voltus.co/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/voltusinc
- group: commercial
  href: https://artifacts.apis.io/voltus/terms/voltus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voltus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voltus/privacy/voltus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voltus-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/voltus/deprecation/voltus-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/voltus-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/voltus/eligibility/voltus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voltus-eligibility.yml
created: '2026-07-27'
description: 'Voltus is a United States virtual power plant (VPP) operator and distributed energy resource (DER) technology platform, headquartered in San Francisco, California, that aggregates commercial, industrial, residential and transportation loads and batteries into wholesale electricity markets across all of North America''s organized markets (AESO, CAISO, ERCOT, IESO, ISO-NE, MISO, NYISO, PJM, SPP). It sits in the demand-response and flexibility layer of the energy value chain: it is not a utility and not a metering data holder, so no Green Button, Consumer Data Right or smart-meter data mandate applies to it — mandate regime is honestly none. Its API posture is unusually good for the sector and unusually split. Voltus runs a genuine public developer portal at api.voltus.co/docs (Docusaurus, no login) with concepts, tutorials, an OpenAPI-generated reference and a changelog, plus a fully anonymous sandbox at sandbox.voltus.co that answers real HTTP requests with the documented public
  key "X-Voltus-API-Key: secret" — a developer can call it before signing anything. Production, however, is partner-only: api.voltus.co/2022-04-15 returns 401 Permission denied to the sandbox key, and real access requires a commercial partnership plus a signed Letter of Authorization per site. Site telemetry and dispatch control are exposed to partners over that account-scoped REST API and over OpenADR 2.0a Simple HTTP PULL with mutual TLS; Voltus publishes no open grid or market data of its own, so consumer/site energy data is available under contract while market data is closed. No downloadable OpenAPI or Swagger document is served — /openapi.json, /swagger.json and /openapi3.yaml all 404 — but the portal is built with the Docusaurus OpenAPI plugin, and the real operation objects (parameters, request bodies, response schemas, examples) were recovered verbatim from the published build and assembled into openapi/voltus-openapi.yml: 10 operations across 8 paths.'
examples:
- key_count: 2
  name: Voltus Dispatch Webhook Payload
  slug: voltus-dispatch-webhook-payload
- key_count: 3
  name: Voltus Get Dispatches 200
  slug: voltus-get-dispatches-200
- key_count: 3
  name: Voltus Get Sites 200
  slug: voltus-get-sites-200
- key_count: 3
  name: Voltus Get Webhooks 200
  slug: voltus-get-webhooks-200
image: https://api.voltus.co/img/voltus.png
layout: provider
modified: '2026-09-16'
name: Voltus
nav: Providers
network: true
overview: 'Voltus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Dispatches API, Sites API, Telemetry API, and 2 more. Tagged areas include Energy, United States, Electricity, Demand Response, and Virtual Power Plant.


  The Voltus catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Voltus'' developer surface includes authentication, documentation, API reference, getting-started guide, sandbox, changelog, support, and 41 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 2
  name: Voltus Rate Limits
  slug: voltus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Voltus API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 1
  slug: voltus-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.2
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.17
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 60.3
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/voltus/voltus-2026-08-17T082820.png
security:
- kind: authentication
  name: Voltus Authentication
  slug: voltus-authentication
  summary_line: apiKey/mutualTLS · 2 schemes
- kind: domain-security
  name: Voltus Domain Security
  slug: voltus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Receive and act on Voltus grid dispatches
  slug: voltus-dispatch-integration
  url: https://artifacts.apis.io/voltus/skills/voltus-dispatch-integration.md
- name: Certify a Voltus integration through the sandbox
  slug: voltus-sandbox-certification
  url: https://artifacts.apis.io/voltus/skills/voltus-sandbox-certification.md
- name: Report and read Voltus site telemetry
  slug: voltus-telemetry-reporting
  url: https://artifacts.apis.io/voltus/skills/voltus-telemetry-reporting.md
- name: Register a Voltus webhook and handle dispatch callbacks
  slug: voltus-webhook-dispatch-listener
  url: https://artifacts.apis.io/voltus/skills/voltus-webhook-dispatch-listener.md
slug: voltus
tags:
- Energy
- United States
- Electricity
- Demand Response
- Virtual Power Plant
- DER
- Grid
- Energy Markets
- Flexibility
- Energy Storage
- OpenADR
- Telemetry
website: https://www.voltus.co/
---
