---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (streamable HTTP) giving AI assistants read-only access to measured utilisation of public EV fast-charging stations: station discovery, utilisation aggregates over GeoJSON are'
  name: Tern EV-Charging Analytics MCP Server
  slug: tern-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/usetern-ai/rate-limits/usetern-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usetern-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/usetern-ai/conventions/usetern-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usetern-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/usetern-ai/sandbox/usetern-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/usetern-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/usetern-ai/authentication/usetern-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usetern-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usetern-ai/scopes/usetern-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/usetern-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/usetern-ai/errors/usetern-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/usetern-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/usetern-ai/conformance/usetern-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usetern-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usetern-ai/well-known/usetern-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usetern-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/usetern-ai/hosts/usetern-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/usetern-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/usetern-ai/integrations/usetern-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/usetern-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/usetern-ai/vendors/usetern-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/usetern-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usetern-ai/security/usetern-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usetern-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usetern.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://usetern.ai/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usetern.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/useternai
- group: operate
  title: ''
  type: Support
  url: mailto:support@surplusmap.com
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://usetern.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://usetern.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://usetern.ai/privacy
created: '2026-12-24'
description: Tern (Tern by SurplusMap, operated by SurplusMap AS, Oslo, Norway) is a pre-launch, agent-native decision layer for EV-charging infrastructure capital. It exposes SurplusMap's observed utilisation data for public fast and high-power charging stations through a hosted, read-only remote MCP server and a Claude connector, answering questions about site demand, peaks, corridor and area benchmarks and estate rankings. Access is granted per team via SurplusMap OAuth sign-in or a Tern API key.
layout: provider
mcp_servers:
- description: Remote MCP server at tern-mcp-537572042041.europe-west4.run.app over streamable HTTP requiring OAuth; 26 tools listed.
  name: Tern EV-Charging Analytics MCP server
  slug: io-github-useternai-usetern
modified: '2026-12-24'
name: Tern
nav: Providers
network: true
overview: 'Tern is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Electric Vehicles, Infrastructure, and Analytics.


  Tern''s developer surface includes sandbox, authentication, documentation, support, and 16 more developer resources.'
plans:
- name: Tern Plans Pricing
  plan_count: 0
  slug: usetern-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Tern Rate Limits
  slug: usetern-ai-rate-limits
scopes:
- name: Tern Scopes
  scope_count: 5
  slug: usetern-ai-scopes
  summary_line: 5 scopes
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.2
      score: 30.8
      weight: 0.15
    base: 20.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.64
  coverage:
    artifact_dirs: 16
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 65.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 30.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tern Authentication
  slug: usetern-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tern Domain Security
  slug: usetern-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: usetern-ai
tags:
- Company
- EV Charging
- Electric Vehicles
- Infrastructure
- Analytics
- MCP
- Energy
- Geospatial
website: https://usetern.ai/
---
