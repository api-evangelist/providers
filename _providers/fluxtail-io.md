---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Fluxtail Agentic Access
  operation_count: 8
  slug: fluxtail-io-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 2
apis:
- baseURL: https://stream.fluxtail.io
  baseurl_source: declared
  description: The Facets API from Fluxtail — 2 operation(s) for facets.
  name: Fluxtail Facets API
  slug: fluxtail-io-facets-api
- baseURL: https://stream.fluxtail.io
  baseurl_source: declared
  description: The Histogram API from Fluxtail — 1 operation(s) for histogram.
  name: Fluxtail Histogram API
  slug: fluxtail-io-histogram-api
- baseURL: https://stream.fluxtail.io
  baseurl_source: declared
  description: The Logs API from Fluxtail — 1 operation(s) for logs.
  name: Fluxtail Logs API
  slug: fluxtail-io-logs-api
- baseURL: https://ingest.fluxtail.io
  baseurl_source: declared
  description: The Receivers API from Fluxtail — 4 operation(s) for receivers.
  name: Fluxtail Receivers API
  slug: fluxtail-io-receivers-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/fluxtail-io/capabilities/fluxtail-io-capability-edges.yml
  title: Fluxtail Business Capability Map
  type: CapabilityMap
  url: capabilities/fluxtail-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fluxtail-io/agentic-access/fluxtail-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fluxtail-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fluxtail-io/plans/fluxtail-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluxtail-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fluxtail-io/rules/fluxtail-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fluxtail-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fluxtail-io/json-ld/fluxtail-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluxtail-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluxtail-io/vocabulary/fluxtail-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluxtail-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fluxtail-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fluxtail-io/data-model/fluxtail-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluxtail-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fluxtail-io/authentication/fluxtail-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluxtail-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/fluxtail-io/errors/fluxtail-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fluxtail-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fluxtail-io/conformance/fluxtail-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluxtail-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fluxtail-io/llms/fluxtail-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluxtail-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/fluxtail-io/mcp/fluxtail-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fluxtail-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fluxtail-io/well-known/fluxtail-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluxtail-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluxtail-io/hosts/fluxtail-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluxtail-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluxtail-io/vendors/fluxtail-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluxtail-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fluxtail.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fluxtail.io/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fluxtail.io/getting-started/first-log/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fluxtail.io/api-reference/ingest/
- group: auth
  href: https://artifacts.apis.io/fluxtail-io/security/fluxtail-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluxtail-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluxtail.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluxtail.io
- group: company
  title: ''
  type: Blog
  url: https://fluxtail.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fluxtail.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://fluxtail.io/contact
created: '2026-11-08'
description: Fluxtail provides centralized log management powered by a Managed Control Plane (MCP). Users can search logs, diagnose errors, and integrate AI tools for automated insights. The platform supports various sources like AWS S3 and ALB logs, offers a 14‑day free trial without a credit card, and includes features such as live tailing, customizable receivers, and OAuth‑based access control for secure operations across teams.
image: https://fluxtail.io/og-card.svg
json_schemas:
- name: Accepted
  property_count: 1
  slug: fluxtail-io-accepted
- name: Cursor
  property_count: 2
  slug: fluxtail-io-cursor
jsonld:
- class_count: 3
  name: Fluxtail Io Context
  property_count: 3
  slug: fluxtail-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fluxtail.io requiring OAuth.
  name: Fluxtail MCP Server
  slug: fluxtail-io-mcp-yml
modified: '2026-11-08'
name: Fluxtail
nav: Providers
network: true
overview: 'Fluxtail publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Facets API, Histogram API, Logs API, and 1 more. Tagged areas include Company, Logging, Centralized, MCP, and Artificial Intelligence.


  The Fluxtail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fluxtail''s developer surface includes authentication, getting-started guide, API reference, documentation, engineering blog, pricing, support, and 19 more developer resources.'
plans:
- name: Fluxtail Plans Pricing
  plan_count: 2
  slug: fluxtail-io-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Fluxtail API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: fluxtail-io-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.76
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fluxtail-io/fluxtail-io-2026-12-08T210154.png
security:
- kind: authentication
  name: Fluxtail Authentication
  slug: fluxtail-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fluxtail Domain Security
  slug: fluxtail-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fluxtail-io
tags:
- Company
- Logging
- Centralized
- MCP
- Artificial Intelligence
website: https://fluxtail.io
---
