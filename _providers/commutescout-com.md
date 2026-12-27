---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CommuteScout Agentic Access
  operation_count: 18
  slug: commutescout-com-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- description: 'Gzipped JSON snapshots of the same records as the map markers (live.json.gz rebuilt every 30 seconds with incidents, closures, chain controls, wildfires and toll prices; signs.json.gz every 5 minutes '
  name: CommuteScout Bulk Snapshots
  slug: bulk-snapshots
- baseURL: https://mcp.commutescout.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Tools API from CommuteScout — 18 operation(s) for tools.
  name: CommuteScout Tools API
  slug: commutescout-com-tools-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/commutescout-com/capabilities/commutescout-com-capability-edges.yml
  title: CommuteScout Business Capability Map
  type: CapabilityMap
  url: capabilities/commutescout-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/commutescout-com/integrations/commutescout-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commutescout-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/commutescout-com/agentic-access/commutescout-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commutescout-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/commutescout-com/rate-limits/commutescout-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commutescout-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commutescout-com/plans/commutescout-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commutescout-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commutescout-com/rules/commutescout-com-rules.yml
  title: ''
  type: Spectral
  url: rules/commutescout-com-rules.yml
- group: design
  href: https://artifacts.apis.io/commutescout-com/json-ld/commutescout-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commutescout-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/commutescout-com/vocabulary/commutescout-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commutescout-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/commutescout-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/commutescout-com/data-model/commutescout-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commutescout-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/commutescout-com/changelog/commutescout-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/commutescout-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/commutescout-com/conventions/commutescout-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commutescout-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/commutescout-com/security/commutescout-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/commutescout-com-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/commutescout-com/lifecycle/commutescout-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/commutescout-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commutescout-com/lifecycle/commutescout-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commutescout-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commutescout-com/errors/commutescout-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/commutescout-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/commutescout-com/conformance/commutescout-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commutescout-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/commutescout-com/overlays/commutescout-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/commutescout-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/commutescout-com/llms/commutescout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commutescout-com-llms.txt
- group: build
  href: https://artifacts.apis.io/commutescout-com/mcp/commutescout-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/commutescout-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/commutescout-com/mcp/commutescout-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commutescout-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/commutescout-com/well-known/commutescout-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/commutescout-com-security.txt
- group: agent
  href: https://artifacts.apis.io/commutescout-com/well-known/commutescout-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commutescout-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/commutescout-com/hosts/commutescout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commutescout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/commutescout-com/vendors/commutescout-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commutescout-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/commutescout-com/packages/commutescout-com-packages.yml
  title: ''
  type: SDKs
  url: packages/commutescout-com-packages.yml
- group: build
  href: https://artifacts.apis.io/commutescout-com/packages/commutescout-com-packages.yml
  title: ''
  type: Packages
  url: packages/commutescout-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/commutescout-com/authentication/commutescout-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commutescout-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://commutescout.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://commutescout.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://commutescout.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.commutescout.com/v1/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://commutescout.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://commutescout.com/contact
- group: company
  title: ''
  type: About
  url: https://commutescout.com/about
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/nicglazkov/commutescout
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/nicglazkov/commutescout-app/releases/latest
- group: agent
  title: ''
  type: LLMsTxt
  url: https://commutescout.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commutescout.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commutescout.com/privacy
- group: auth
  href: https://artifacts.apis.io/commutescout-com/security/commutescout-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/commutescout-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/commutescout-com/security/commutescout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commutescout-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/commutescout-com/terms/commutescout-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commutescout-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commutescout-com/privacy/commutescout-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commutescout-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commutescout-com/eligibility/commutescout-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commutescout-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commutescout-com/ai-preferences/commutescout-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commutescout-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/commutescout-com/data-license/commutescout-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commutescout-com-data-license.yml
created: '2026-11-04'
description: CommuteScout is an independent, MIT-licensed live road conditions map, route planner and driving app (iPhone and Android) that reads 53 official agency feeds across 37 US states - CHP dispatch, Caltrans and state DOT closures and incidents, chain controls, cameras, message signs, wildfire perimeters, road weather and toll prices - with per-source timestamps. For developers it offers a REST API with a published OpenAPI document and a public hosted MCP server (mcp.commutescout.com) for trip planning, best time to leave, incidents, closures and event history.
image: https://commutescout.com/static/shots/og.png
jsonld:
- class_count: 1
  name: Commutescout Com Context
  property_count: 1
  slug: commutescout-com-context
layout: provider
mcp_servers:
- description: 'Official hosted MCP server for CommuteScout: trip planning, best time to leave, and live road, traffic and weather data for 37 US states.'
  name: CommuteScout MCP Server
  slug: commutescout-mcp-server
modified: '2026-11-04'
name: CommuteScout
nav: Providers
network: true
overview: 'CommuteScout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Tools API, and 1 more. Tagged areas include Company, Traffic, Road Conditions, Transportation, and Navigation.


  The CommuteScout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CommuteScout''s developer surface includes changelog, authentication, documentation, API reference, pricing, support, and 41 more developer resources.'
plans:
- name: CommuteScout Plans Pricing
  plan_count: 2
  slug: commutescout-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 7
  name: CommuteScout Rate Limits
  slug: commutescout-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: CommuteScout API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: commutescout-com-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 55.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.38
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CommuteScout Authentication
  slug: commutescout-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: CommuteScout Domain Security
  slug: commutescout-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CommuteScout Vulnerability Disclosure
  slug: commutescout-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: check-california-corridor
  slug: commutescout-com-check-california-corridor
  url: https://artifacts.apis.io/commutescout-com/skills/commutescout-com-check-california-corridor.md
- name: check-road-conditions
  slug: commutescout-com-check-road-conditions
  url: https://artifacts.apis.io/commutescout-com/skills/commutescout-com-check-road-conditions.md
- name: plan-a-drive
  slug: commutescout-com-plan-a-drive
  url: https://artifacts.apis.io/commutescout-com/skills/commutescout-com-plan-a-drive.md
slug: commutescout-com
tags:
- Company
- Traffic
- Road Conditions
- Transportation
- Navigation
- Route Planning
- Maps
- MCP
- Open Source
website: https://commutescout.com/
---
