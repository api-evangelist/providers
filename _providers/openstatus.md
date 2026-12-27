---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: OpenStatus Agentic Access
  operation_count: 22
  slug: openstatus-agentic-access
  summary_line: 22 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.openstatus.dev/v1
  baseurl_source: declared
  description: On-demand synthetic checks.
  name: OpenStatus Check API
  slug: openstatus-check-api
- baseURL: https://api.openstatus.dev/v1
  baseurl_source: declared
  description: Incidents automatically opened when a monitor fails.
  name: OpenStatus Incident API
  slug: openstatus-incident-api
- baseURL: https://api.openstatus.dev/v1
  baseurl_source: declared
  description: HTTP, TCP, and DNS uptime monitors.
  name: OpenStatus Monitor API
  slug: openstatus-monitor-api
- baseURL: https://api.openstatus.dev/v1
  baseurl_source: declared
  description: Public status pages and subscribers.
  name: OpenStatus Page API
  slug: openstatus-page-api
- baseURL: https://api.openstatus.dev/v1
  baseurl_source: declared
  description: Status reports and their updates.
  name: OpenStatus Status Report API
  slug: openstatus-status-report-api
artifact_total: 21
collections:
- collection_type: open
  name: OpenStatus Check API
  slug: open-openstatus-check-api
- collection_type: open
  name: OpenStatus Check Incident API
  slug: open-openstatus-incident-api
- collection_type: open
  name: OpenStatus Check Monitor API
  slug: open-openstatus-monitor-api
- collection_type: open
  name: OpenStatus Check Page API
  slug: open-openstatus-page-api
- collection_type: open
  name: OpenStatus Check Status Report API
  slug: open-openstatus-status-report-api
- collection_type: open
  name: OpenStatus API
  slug: open-openstatus
common:
- group: other
  href: https://artifacts.apis.io/openstatus/capabilities/openstatus-capability-edges.yml
  title: OpenStatus Business Capability Map
  type: CapabilityMap
  url: capabilities/openstatus-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/openstatus/vendor-facets/openstatus-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/openstatus-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/openstatus/agentic-access/openstatus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openstatus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openstatus/security/openstatus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openstatus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openstatus/security/openstatus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openstatus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openstatus/security/openstatus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openstatus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openstatus/authentication/openstatus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openstatus-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openstatusHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openstatushq
- group: company
  title: ''
  type: Website
  url: https://www.openstatus.dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.openstatus.dev/docs
- group: commercial
  href: https://artifacts.apis.io/openstatus/plans/openstatus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openstatus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openstatus/rate-limits/openstatus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openstatus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openstatus/finops/openstatus-finops.yml
  title: ''
  type: FinOps
  url: finops/openstatus-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.openstatus.dev/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openstatushq/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openstatushq/openstatus
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openstatushq/data-table-filters
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openstatushq/stromboli
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.openstatus.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://openstatus.dev/.well-known/agent-skills/index.json
created: '2026-06-21'
description: OpenStatus is an open-source synthetic monitoring and status-page platform. It runs HTTP, TCP, and DNS uptime checks from 28 global regions, publishes hosted and self-hostable status pages, and manages incidents and status reports. The OpenStatus REST API at https://api.openstatus.dev/v1 lets teams programmatically manage monitors, status pages, status reports, incidents, and on-demand checks. The platform is free to self-host (AGPL-3.0) and also available as a managed cloud service.
finops:
- has_sources: true
  method: generated
  name: OpenStatus Finops
  primary_unit: ''
  service_category: Management and Governance
  slug: openstatus-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openstatus.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.openstatus.dev over HTTP.
  name: OpenStatus MCP Server
  slug: openstatus
modified: '2026-06-21'
name: OpenStatus
nav: Providers
network: true
overview: 'OpenStatus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Check API, Incident API, Monitor API, and 2 more. Tagged areas include Monitoring, Synthetic Monitoring, Uptime, Status Pages, and Incidents.


  The OpenStatus catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenStatus'' developer surface includes authentication, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: OpenStatus Plans Pricing
  plan_count: 6
  slug: openstatus-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 6
  name: OpenStatus Rate Limits
  slug: openstatus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: OpenStatus API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 5
  slug: openstatus-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.69
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 58.1
    developer_ergonomics: 30.7
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openstatus/openstatus-2026-08-07T190644.png
security:
- kind: authentication
  name: OpenStatus Authentication
  slug: openstatus-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenStatus Domain Security
  slug: openstatus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenStatus Vulnerability Disclosure
  slug: openstatus-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: OpenStatus Trust Center
  slug: openstatus-trust-center
  summary_line: SOC 2
slug: openstatus
tags:
- Monitoring
- Synthetic Monitoring
- Uptime
- Status Pages
- Incidents
- Open Source
- Observability
website: https://www.openstatus.dev
---
