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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Jitsu Agentic Access
  operation_count: 4
  slug: jitsu-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- baseURL: https://use.jitsu.com
  baseurl_source: declared
  description: The Batch API from Jitsu — 2 operation(s) for batch.
  name: Jitsu Batch API
  slug: jitsu-batch-api
- baseURL: https://use.jitsu.com
  baseurl_source: declared
  description: The Ingestion API from Jitsu — 2 operation(s) for ingestion.
  name: Jitsu Ingestion API
  slug: jitsu-ingestion-api
artifact_total: 14
collections:
- collection_type: open
  name: Jitsu Event Ingestion Batch API
  slug: open-jitsu-batch-api
- collection_type: open
  name: Jitsu Event Batch Ingestion API
  slug: open-jitsu-ingestion-api
- collection_type: open
  name: Jitsu Event Ingestion API
  slug: open-jitsu
common:
- group: company
  title: ''
  type: Blog
  url: https://jitsu.com/blog
- group: other
  href: https://artifacts.apis.io/jitsu/capabilities/jitsu-capability-edges.yml
  title: Jitsu Business Capability Map
  type: CapabilityMap
  url: capabilities/jitsu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jitsu/agentic-access/jitsu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jitsu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jitsu/security/jitsu-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jitsu-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jitsu/security/jitsu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jitsu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jitsu/authentication/jitsu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jitsu-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jitsucom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jitsu-com
- group: company
  title: ''
  type: Website
  url: https://jitsu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://jitsu.com/docs
- group: commercial
  href: https://artifacts.apis.io/jitsu/plans/jitsu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jitsu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jitsu/rate-limits/jitsu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jitsu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jitsu/finops/jitsu-finops.yml
  title: ''
  type: FinOps
  url: finops/jitsu-finops.yml
- group: other
  href: https://artifacts.apis.io/jitsu/compliance/jitsu-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jitsu-compliance.yml
created: '2026-06-21'
description: Jitsu is an open-source, real-time event data pipeline and customer data platform (a Segment alternative). It collects events from websites, apps, and servers and streams them to data warehouses and other destinations. Jitsu is available as MIT-licensed self-hosted software (github.com/jitsucom/jitsu) and as a managed Jitsu Cloud (use.jitsu.com); both expose the same HTTP event ingestion API authenticated with a Write Key.
finops:
- has_sources: true
  method: generated
  name: Jitsu Finops
  primary_unit: ''
  service_category: Analytics
  slug: jitsu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jitsu.png
layout: provider
mcp_servers:
- description: Remote MCP server at use.jitsu.com over HTTP.
  name: Jitsu MCP Server
  slug: jitsu
modified: '2026-10-06'
name: Jitsu
nav: Providers
network: true
overview: 'Jitsu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Batch API and Ingestion API. Tagged areas include Event Data, CDP, Data Pipeline, Analytics, and Open Source.


  The Jitsu catalog on APIs.io includes 1 Spectral governance ruleset.


  Jitsu''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: Jitsu Plans Pricing
  plan_count: 4
  slug: jitsu-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Jitsu Rate Limits
  slug: jitsu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Jitsu API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: jitsu-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.92
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 32.9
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jitsu/jitsu-2026-07-25T223202.png
security:
- kind: authentication
  name: Jitsu Authentication
  slug: jitsu-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Jitsu Domain Security
  slug: jitsu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Jitsu Trust Center
  slug: jitsu-trust-center
  summary_line: SOC 2, GDPR
slug: jitsu
tags:
- Event Data
- CDP
- Data Pipeline
- Analytics
- Open Source
- Ingestion
- Customer Data Platform
website: https://jitsu.com/
---
