---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.medtrainer.com
  baseurl_source: declared
  description: Public department lookup endpoints
  name: MedTrainer Departments API
  slug: medtrainer-departments-api
- baseURL: https://api.medtrainer.com
  baseurl_source: declared
  description: Public division lookup and mutation endpoints
  name: MedTrainer Divisions API
  slug: medtrainer-divisions-api
- baseURL: https://api.medtrainer.com
  baseurl_source: declared
  description: Public location lookup and mutation endpoints
  name: MedTrainer Locations API
  slug: medtrainer-locations-api
- baseURL: https://api.medtrainer.com
  baseurl_source: declared
  description: Public position lookup endpoints
  name: MedTrainer Positions API
  slug: medtrainer-positions-api
- baseURL: https://api.medtrainer.com
  baseurl_source: declared
  description: Public practitioner category lookup endpoints
  name: MedTrainer Practitioner Categories API
  slug: medtrainer-practitioner-categories-api
- baseURL: https://api.medtrainer.com
  baseurl_source: declared
  description: Public practitioner lookup, search, and mutation endpoints
  name: MedTrainer Practitioners API
  slug: medtrainer-practitioners-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/medtrainer/capabilities/medtrainer-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/medtrainer-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/medtrainer/security/medtrainer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/medtrainer-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://medtrainer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.medtrainer.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.medtrainer.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.medtrainer.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.medtrainer.com/docs#section/Getting-started
- group: company
  title: ''
  type: Blog
  url: https://medtrainer.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://medtrainer.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://support.medtrainer.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://medtrainer.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://medtrainer.com/demo/
- group: start
  title: ''
  type: Login
  url: https://medtrainer.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medtrainer.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medtrainer.com/privacy/
- group: auth
  title: ''
  type: Security
  url: https://medtrainer.com/security/
- group: auth
  href: https://artifacts.apis.io/medtrainer/conformance/medtrainer-conformance.yml
  title: ''
  type: Compliance
  url: conformance/medtrainer-conformance.yml
- group: docs
  href: https://artifacts.apis.io/medtrainer/openapi/_original/medtrainer-public-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/medtrainer-public-api-openapi.json
- group: auth
  href: https://artifacts.apis.io/medtrainer/authentication/medtrainer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medtrainer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/medtrainer/scopes/medtrainer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/medtrainer-scopes.yml
- group: design
  href: https://artifacts.apis.io/medtrainer/conventions/medtrainer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medtrainer-conventions.yml
- group: design
  href: https://artifacts.apis.io/medtrainer/errors/medtrainer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medtrainer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medtrainer/data-model/medtrainer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medtrainer-data-model.yml
- group: design
  href: https://artifacts.apis.io/medtrainer/conformance/medtrainer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medtrainer-conformance.yml
- group: design
  href: https://artifacts.apis.io/medtrainer/lifecycle/medtrainer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medtrainer-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/medtrainer/rate-limits/medtrainer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/medtrainer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/medtrainer/plans/medtrainer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medtrainer-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/medtrainer/overlays/medtrainer-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medtrainer-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/medtrainer/well-known/medtrainer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medtrainer-well-known.yml
- group: other
  href: https://artifacts.apis.io/medtrainer/well-known/medtrainer-auth-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/medtrainer-auth-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/medtrainer/mcp/medtrainer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/medtrainer-mcp.yml
- group: build
  href: https://artifacts.apis.io/medtrainer/mcp/medtrainer-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/medtrainer-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/medtrainer/llms/medtrainer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medtrainer-llms.txt
- group: agent
  href: https://artifacts.apis.io/medtrainer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/medtrainer/security/medtrainer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medtrainer-domain-security.yml
created: '2026-08-25'
description: 'MedTrainer is a healthcare workforce compliance software company that consolidates learning management, credentialing and provider enrollment, document and policy management, incident reporting, safety plans, contract management and exclusion/sanction monitoring into a single all-in-one platform for medical practices, ambulatory surgery centers, urgent care, behavioral health, dental groups, community health centers and long-term care organizations. The company publishes a MedTrainer Public API at api.medtrainer.com, documented with an OpenAPI 3.1 definition rendered through Redoc, that lets external integrations search and manage the core provider directory — locations, divisions, departments, positions, practitioner categories and practitioners. The API is notable for being FHIR-aligned: resource payloads use HL7 FHIR shapes and the application/fhir+json media type, searches return FHIR Bundle envelopes with FHIR search parameters (_count, _page, _elements), and every error
  is returned as a FHIR OperationOutcome. Access is customer-gated behind an API key generated from the platform Organization settings, and the wider platform authenticates against an Auth0-backed OpenID Connect provider at auth.medtrainer.com.'
finops:
- has_sources: true
  method: derived
  name: MedTrainer Finops
  primary_unit: ''
  service_category: ''
  slug: medtrainer-finops
  template: true
image: https://medtrainer.com/wp-content/uploads/2023/04/MedTrainerLogo.svg
layout: provider
mcp_servers:
- description: MedTrainer serves a live, OAuth-protected remote MCP endpoint from its WordPress marketing site at medtrainer.com. It was discovered through RFC 9728 protected-resource metadata at https://medtrainer.
  name: MedTrainer MCP Server (WordPress MCP Adapter)
  slug: medtrainer-mcp-server-wordpress-mcp-adapter
modified: '2026-09-16'
name: MedTrainer
nav: Providers
network: true
overview: 'MedTrainer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Departments API, Divisions API, Locations API, and 3 more. Tagged areas include Company, Healthcare, Compliance, Credentialing, and LMS.


  The MedTrainer catalog on APIs.io includes 1 Spectral governance ruleset.


  MedTrainer''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 28 more developer resources.'
plans:
- name: MedTrainer Plans Pricing
  plan_count: 3
  slug: medtrainer-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: MedTrainer Rate Limits
  slug: medtrainer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: MedTrainer API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 5
  slug: medtrainer-rules
scopes:
- name: MedTrainer Scopes
  scope_count: 0
  slug: medtrainer-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.4
      facet: regulatory
      mean: 12.1
      score: 41.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.82
  coverage:
    artifact_dirs: 31
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 56.7
    developer_ergonomics: 58.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 55.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 41.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/medtrainer/medtrainer-2026-09-02T150458.png
security:
- kind: authentication
  name: MedTrainer Authentication
  slug: medtrainer-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: MedTrainer Domain Security
  slug: medtrainer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MedTrainer Vulnerability Disclosure
  slug: medtrainer-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: medtrainer-manage-locations-and-divisions
  slug: medtrainer-manage-locations-and-divisions
- name: medtrainer-onboard-practitioner
  slug: medtrainer-onboard-practitioner
- name: medtrainer-sync-provider-directory
  slug: medtrainer-sync-provider-directory
slug: medtrainer
tags:
- Company
- Healthcare
- Compliance
- Credentialing
- LMS
- Provider Directory
- FHIR
- HL7
- Training
- Risk Management
- Software-as-a-Service
website: https://medtrainer.com/
---
