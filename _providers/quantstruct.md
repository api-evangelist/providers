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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 2
  name: Quantstruct Agentic Access
  operation_count: 15
  slug: quantstruct-agentic-access
  summary_line: 15 operations · 7 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://quantstruct.com
  baseurl_source: declared
  description: The App API from Quantstruct, for app.
  name: Quantstruct App API
  slug: quantstruct-app-api
- baseURL: https://api.plantstore.dev/v3
  baseurl_source: declared
  description: Everything about your Plants
  name: Quantstruct Plant API
  slug: quantstruct-plant-api
- baseURL: https://api.plantstore.dev/v3
  baseurl_source: declared
  description: Operations about user
  name: Quantstruct User API
  slug: quantstruct-user-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/quantstruct/a2a/quantstruct-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/quantstruct-a2a.yml
- group: other
  href: https://artifacts.apis.io/quantstruct/hosts/quantstruct-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quantstruct-hosts.yml
- group: other
  href: https://artifacts.apis.io/quantstruct/vendors/quantstruct-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quantstruct-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.quantstruct.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quantstruct.com/
- group: agent
  href: https://artifacts.apis.io/quantstruct/agentic-access/quantstruct-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quantstruct-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/quantstruct/rules/quantstruct-rules.yml
  title: ''
  type: Spectral
  url: rules/quantstruct-rules.yml
- group: design
  href: https://artifacts.apis.io/quantstruct/errors/quantstruct-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quantstruct-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quantstruct/conformance/quantstruct-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quantstruct-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quantstruct/llms/quantstruct-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantstruct-llms.txt
- group: design
  href: https://artifacts.apis.io/quantstruct/conventions/quantstruct-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quantstruct-conventions.yml
- group: auth
  href: https://artifacts.apis.io/quantstruct/authentication/quantstruct-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quantstruct-authentication.yml
- group: agent
  href: https://artifacts.apis.io/quantstruct/well-known/quantstruct-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quantstruct-well-known.yml
- group: build
  href: https://artifacts.apis.io/quantstruct/integrations/quantstruct-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quantstruct-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/quantstruct/security/quantstruct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantstruct-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantstruct.com
- group: docs
  title: ''
  type: APIReference
  url: https://quantstruct.com/app/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quantstruct.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quantstruct
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quantstruct
- group: company
  title: ''
  type: Twitter
  url: https://x.com/quantstruct
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://quantstruct.com/privacy-policy
created: '2026-12-23'
description: Quantstruct, Inc. is a San Francisco robotics company building robotic systems for repetitive, physically demanding hotel housekeeping work, starting with linen folding and moving on to bed turnover and bathroom cleaning, and running paid pilots with hotel operators and commercial laundry teams. The company previously sold an AI documentation product that tested, verified and updated developer docs automatically (its previous site is archived at quantstruct.com/backup). Its one published API is the Laundry Control API, a SmartThings Devices wrapper that reads and controls washers and dryers.
image: https://quantstruct.com/favicon/android-chrome-512x512.png
json_schemas:
- name: PlantResponse
  property_count: 4
  slug: quantstruct-plant-response
- name: Plant
  property_count: 4
  slug: quantstruct-plant
- name: UserAuthResponse
  property_count: 2
  slug: quantstruct-user-auth-response
- name: User
  property_count: 3
  slug: quantstruct-user
layout: provider
modified: '2026-12-23'
name: Quantstruct
nav: Providers
network: true
overview: 'Quantstruct publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: App API, Plant API, and User API. Tagged areas include Company, Robotics, Hospitality, Housekeeping, and Laundry.


  The Quantstruct catalog on APIs.io includes 1 Spectral governance ruleset.


  Quantstruct''s developer surface includes getting-started guide, documentation, authentication, API reference, and 18 more developer resources.'
plans:
- name: Quantstruct Plans Pricing
  plan_count: 0
  slug: quantstruct-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Quantstruct Rate Limits
  slug: quantstruct-rate-limits
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Quantstruct API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: quantstruct-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.94
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 51.7
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Quantstruct Authentication
  slug: quantstruct-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Quantstruct Domain Security
  slug: quantstruct-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quantstruct
tags:
- Company
- Robotics
- Hospitality
- Housekeeping
- Laundry
- Automation
- IoT
website: https://quantstruct.com
---
