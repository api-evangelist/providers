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
    agent_skills: platform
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: enSights Agentic Access
  operation_count: 26
  slug: ensights-agentic-access
  summary_line: 26 operations · 7 acting
api_count: 1
apis:
- baseURL: https://external-api.ensights.ai
  baseurl_source: declared
  description: Authenticate third-party applications to obtain an access token
  name: enSights Authentication API
  slug: ensights-authentication-api
- baseURL: https://external-api.ensights.ai
  baseurl_source: declared
  description: Fleet and meter data for distributed energy portfolios
  name: enSights Fleets Management API
  slug: ensights-fleets-management-api
- baseURL: https://external-api.ensights.ai
  baseurl_source: declared
  description: Open and historical alerts across solar, storage, and EV assets
  name: enSights Insights & Alerts API
  slug: ensights-insights-alerts-api
- baseURL: https://external-api.ensights.ai
  baseurl_source: declared
  description: Service calls, maintenance tasks, and technician comments
  name: enSights Maintenance API
  slug: ensights-maintenance-api
- baseURL: https://external-api.ensights.ai
  baseurl_source: declared
  description: Solar PV system data, energy generation, and performance analytics
  name: enSights Solar API
  slug: ensights-solar-api
- baseURL: https://external-api.ensights.ai
  baseurl_source: declared
  description: Battery storage system metadata and energy data
  name: enSights Storage API
  slug: ensights-storage-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/ensights/agentic-access/ensights-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ensights-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ensights/rules/ensights-rules.yml
  title: ''
  type: Spectral
  url: rules/ensights-rules.yml
- group: design
  href: https://artifacts.apis.io/ensights/vocabulary/ensights-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ensights-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ensights/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ensights/authentication/ensights-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ensights-authentication.yml
- group: design
  href: https://artifacts.apis.io/ensights/errors/ensights-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ensights-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ensights/conformance/ensights-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ensights-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ensights/llms/ensights-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ensights-llms.txt
- group: auth
  href: https://artifacts.apis.io/ensights/well-known/ensights-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ensights-support-security.txt
- group: agent
  href: https://artifacts.apis.io/ensights/well-known/ensights-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ensights-well-known.yml
- group: other
  href: https://artifacts.apis.io/ensights/hosts/ensights-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ensights-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ensights.ai/en/
- group: company
  title: ''
  type: Newsroom
  url: https://ensights.ai/press
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ensights.ai/reference/post_app-auth
- group: auth
  href: https://artifacts.apis.io/ensights/security/ensights-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ensights-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ensights.ai
- group: docs
  title: ''
  type: Documentation
  url: https://ensights.ai/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://files.ensights.ai/policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://files.ensights.ai/terms.pdf
- group: company
  title: ''
  type: Blog
  url: https://ensights.ai/resources
created: '2026-12-01'
description: enSights provides data analytics and insights platforms for businesses, enabling them to aggregate, visualize, and act upon large volumes of operational data. The company focuses on delivering customizable dashboards, real-time reporting, and AI-driven recommendations to improve decision-making across various industries. enSights aims to simplify complex data workflows, offering integrations with popular data sources and enterprise systems, while maintaining strong security and compliance standards.
image: https://framerusercontent.com/images/oxZN3lyuYdEsxfN1XllH1RVF3U8.png
layout: provider
modified: '2026-12-01'
name: enSights
nav: Providers
network: true
overview: 'enSights publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Fleets Management API, Insights & Alerts API, and 3 more. Tagged areas include Company, Data Analytics, Artificial Intelligence, Energy Management, and Business Intelligence.


  The enSights catalog on APIs.io includes 1 Spectral governance ruleset.


  enSights'' developer surface includes authentication, support, API reference, documentation, engineering blog, and 15 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: enSights API Rules
  rule_count: 50
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 10
  slug: ensights-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 13.2
      score: 20.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 53.7
    developer_ergonomics: 41.2
    discoverability: 85.7
    operational_transparency: 9.5
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: enSights Authentication
  slug: ensights-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: enSights Domain Security
  slug: ensights-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ensights
tags:
- Company
- Data Analytics
- Artificial Intelligence
- Energy Management
- Business Intelligence
website: https://ensights.ai
---
