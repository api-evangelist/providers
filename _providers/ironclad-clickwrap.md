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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Ironclad Clickwrap Agentic Access
  operation_count: 12
  slug: ironclad-clickwrap-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- baseURL: https://pactsafe.io
  baseurl_source: declared
  description: Send acceptance, rejection, and view events.
  name: Ironclad Clickwrap Activity API
  slug: ironclad-clickwrap-activity-api
- baseURL: https://pactsafe.io
  baseurl_source: declared
  description: Manage individual contract documents.
  name: Ironclad Clickwrap Contracts API
  slug: ironclad-clickwrap-contracts-api
- baseURL: https://pactsafe.io
  baseurl_source: declared
  description: Manage clickwrap groups (containers of contracts).
  name: Ironclad Clickwrap Groups API
  slug: ironclad-clickwrap-groups-api
- baseURL: https://pactsafe.io
  baseurl_source: declared
  description: Manage end users who accept agreements.
  name: Ironclad Clickwrap Signers API
  slug: ironclad-clickwrap-signers-api
- baseURL: https://pactsafe.io
  baseurl_source: declared
  description: Manage sites that host clickwrap groups.
  name: Ironclad Clickwrap Sites API
  slug: ironclad-clickwrap-sites-api
artifact_total: 19
collections:
- collection_type: open
  name: Ironclad Clickwrap Activity API
  slug: open-ironclad-clickwrap-activity-api
- collection_type: open
  name: Ironclad Clickwrap Activity Contracts API
  slug: open-ironclad-clickwrap-contracts-api
- collection_type: open
  name: Ironclad Clickwrap Activity Groups API
  slug: open-ironclad-clickwrap-groups-api
- collection_type: open
  name: Ironclad Clickwrap Activity Signers API
  slug: open-ironclad-clickwrap-signers-api
- collection_type: open
  name: Ironclad Clickwrap Activity Sites API
  slug: open-ironclad-clickwrap-sites-api
- collection_type: open
  name: Ironclad Clickwrap API
  slug: open-ironclad-clickwrap
common:
- group: commercial
  href: https://artifacts.apis.io/ironclad-clickwrap/plans/ironclad-clickwrap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ironclad-clickwrap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ironclad-clickwrap/rate-limits/ironclad-clickwrap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ironclad-clickwrap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ironclad-clickwrap/finops/ironclad-clickwrap-finops.yml
  title: ''
  type: FinOps
  url: finops/ironclad-clickwrap-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://ironcladapp.com/resources/articles
- group: other
  href: https://artifacts.apis.io/ironclad-clickwrap/capabilities/ironclad-clickwrap-capability-edges.yml
  title: Ironclad Clickwrap Business Capability Map
  type: CapabilityMap
  url: capabilities/ironclad-clickwrap-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ironclad-clickwrap/agentic-access/ironclad-clickwrap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ironclad-clickwrap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ironclad-clickwrap/security/ironclad-clickwrap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ironclad-clickwrap-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ironclad-clickwrap/security/ironclad-clickwrap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironclad-clickwrap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ironclad-clickwrap/authentication/ironclad-clickwrap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ironclad-clickwrap-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pactsafe
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ironclad-inc-
- group: start
  title: ''
  type: Portal
  url: https://clickwrap-developer.ironcladapp.com/
- group: company
  title: ''
  type: Website
  url: https://ironcladapp.com/
- group: operate
  title: ''
  type: Support
  url: https://ironcladapp.com/support/
- group: build
  title: ''
  type: Integrations
  url: https://ironcladapp.com/product/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://clickwrap-developer.ironcladapp.com/llms.txt
created: '2025-02-17'
description: Ironclad Clickwrap is a developer-friendly platform for implementing clickwrap agreements, terms of service, and contract acceptance workflows. The Ironclad Clickwrap API enables developers to programmatically manage clickwrap agreements, record user acceptance, and generate audit trails.
finops:
- has_sources: false
  method: generated
  name: Ironclad Clickwrap Finops
  primary_unit: request
  service_category: API
  slug: ironclad-clickwrap-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ironclad-clickwrap.png
layout: provider
modified: '2026-10-06'
name: Ironclad Clickwrap
nav: Providers
network: true
overview: 'Ironclad Clickwrap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Activity API, Contracts API, Groups API, and 2 more. Tagged areas include Agreements, Compliance, Contracts, and Legal.


  The Ironclad Clickwrap catalog on APIs.io includes 1 Spectral governance ruleset.


  Ironclad Clickwrap''s developer surface includes engineering blog, authentication, developer portal, support, and 12 more developer resources.'
plans:
- name: Ironclad Clickwrap Plans Pricing
  plan_count: 3
  slug: ironclad-clickwrap-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Ironclad Clickwrap Rate Limits
  slug: ironclad-clickwrap-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Ironclad Clickwrap API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: ironclad-clickwrap-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.44
  coverage:
    artifact_dirs: 17
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 48.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ironclad-clickwrap/ironclad-clickwrap-2026-06-20T183613.png
security:
- kind: authentication
  name: Ironclad Clickwrap Authentication
  slug: ironclad-clickwrap-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ironclad Clickwrap Domain Security
  slug: ironclad-clickwrap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Ironclad Clickwrap Trust Center
  slug: ironclad-clickwrap-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR, CSA STAR
slug: ironclad-clickwrap
tags:
- Agreements
- Compliance
- Contracts
- Legal
website: https://ironcladapp.com/
---
