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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Stackmint Agentic Access
  operation_count: 11
  slug: stackmint-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- description: 'REST API for managing Stackmint workflows. Provides endpoints for listing and retrieving clients (orgs), enumerating and running Branches (composable workflows) and Buds (atomic execution units), and '
  name: Stackmint Platform API
  slug: platform-api
- baseURL: https://api.stackmint.ai/v1
  baseurl_source: declared
  description: The Admin API from Stackmint — 2 operation(s) for admin.
  name: Stackmint Admin API
  slug: stackmint-admin-api
- baseURL: https://api.stackmint.ai/v1
  baseurl_source: declared
  description: The Clients API from Stackmint — 9 operation(s) for clients.
  name: Stackmint Clients API
  slug: stackmint-clients-api
artifact_total: 13
collections:
- collection_type: open
  name: Stackmint Platform Admin API
  slug: open-stackmint-admin-api
- collection_type: open
  name: Stackmint Platform Admin Clients API
  slug: open-stackmint-clients-api
- collection_type: open
  name: Stackmint Platform API
  slug: open-stackmint
common:
- group: other
  href: https://artifacts.apis.io/stackmint/capabilities/stackmint-capability-edges.yml
  title: Stackmint Business Capability Map
  type: CapabilityMap
  url: capabilities/stackmint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stackmint/agentic-access/stackmint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stackmint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stackmint/security/stackmint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stackmint-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stackmint/security/stackmint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stackmint-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stackmint/security/stackmint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackmint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stackmint/authentication/stackmint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackmint-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://stackmint.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://stackmint.ai/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://stackmint.ai/en/api-reference
- group: other
  title: ''
  type: Semantic Standard
  url: https://stackmint.ai/en/semantic-standard
- group: company
  title: ''
  type: Blog
  url: https://stackmint.ai/en/blog
- group: start
  title: ''
  type: Signup
  url: https://stackmint.ai/en/signup
- group: other
  title: ''
  type: Models
  url: https://stackmint.ai/en/models
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stackmint-ai
- group: operate
  title: ''
  type: Support
  url: mailto:api@stackmint.ai
created: '2026-05-15'
description: Stackmint is a governed execution platform for enterprise AI workflows. Rather than deploying raw agents, the platform packages AI capabilities with built-in controls — budget circuit breakers, human approval gates, compliance routing, and ROI measurement — so organizations can move AI projects from research into production with auditable execution paths. The platform exposes a Semantic Execution Layer (SEL) of ontology, semantics, branches, agents, and runtime/audit, and offers a REST API for managing clients, branches (workflows), buds (atomic units), and MCP-compatible tool surfaces for LLM integration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stackmint.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.stackmint.ai over HTTP.
  name: Stackmint MCP Server
  slug: stackmint
modified: '2026-05-15'
name: Stackmint
nav: Providers
network: true
overview: 'Stackmint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Admin API, Clients API, and 1 more. Tagged areas include AI Governance, AI Agents, Workflow Automation, Enterprise AI, and MCP.


  The Stackmint catalog on APIs.io includes 1 Spectral governance ruleset.


  Stackmint''s developer surface includes authentication, documentation, API reference, engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Stackmint API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: stackmint-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stackmint/stackmint-2026-06-20T194447.png
security:
- kind: authentication
  name: Stackmint Authentication
  slug: stackmint-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Stackmint Domain Security
  slug: stackmint-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Stackmint Vulnerability Disclosure
  slug: stackmint-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Stackmint Trust Center
  slug: stackmint-trust-center
  summary_line: ISO 27001, GDPR
slug: stackmint
tags:
- AI Governance
- AI Agents
- Workflow Automation
- Enterprise AI
- MCP
- Semantic Layer
- Audit
- Compliance
website: https://stackmint.ai/
---
