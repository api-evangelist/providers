---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Litmus Agentic Access
  operation_count: 57
  slug: litmus-agentic-access
  summary_line: 57 operations · 25 acting
api_count: 4
apis:
- baseURL: https://analytics-api.litmus.com/api/v1
  baseurl_source: contract
  description: Campaign engagement metrics and breakdowns
  name: Litmus Analytics API
  slug: litmus-analytics-api
- baseURL: https://analytics-api.litmus.com/api/v1
  baseurl_source: contract
  description: Email campaign tracking and management
  name: Litmus Campaigns API
  slug: litmus-campaigns-api
- baseURL: https://instant-api.litmus.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Available email client configurations
  name: Litmus Clients API
  slug: litmus-clients-api
- baseURL: https://instant-api.litmus.com/v1
  baseurl_source: declared
  description: Email preview generation and management
  name: Litmus Previews API
  slug: litmus-previews-api
- baseURL: https://previews-api.litmus.com/api/v1
  baseurl_source: contract
  description: Test result retrieval
  name: Litmus Results API
  slug: litmus-results-api
- baseURL: https://previews-api.litmus.com/api/v1
  baseurl_source: contract
  description: Email test creation and management
  name: Litmus Tests API
  slug: litmus-tests-api
- baseURL: https://analytics-api.litmus.com
  baseurl_source: contract
  description: The FtpSites API from Litmus — 1 operation(s) for ftpsites.
  name: Litmus Ftp Sites API
  slug: litmus-ftpsites-api
artifact_total: 24
collections:
- collection_type: open
  name: Litmus Email Analytics API
  slug: open-litmus-analytics-api
- collection_type: open
  name: Litmus Email Analytics Campaigns API
  slug: open-litmus-campaigns-api
- collection_type: open
  name: Litmus Email Analytics Clients API
  slug: open-litmus-clients-api
- collection_type: open
  name: Litmus Email Analytics API
  slug: open-litmus-email-analytics
- collection_type: open
  name: Litmus Instant API
  slug: open-litmus-instant
- collection_type: open
  name: Litmus Email Analytics Results API
  slug: open-litmus-results-api
- collection_type: open
  name: Litmus Email Analytics Tests API
  slug: open-litmus-tests-api
common:
- group: commercial
  href: https://artifacts.apis.io/litmus/plans/litmus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/litmus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/litmus/rate-limits/litmus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/litmus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/litmus/finops/litmus-finops.yml
  title: ''
  type: FinOps
  url: finops/litmus-finops.yml
- group: other
  href: https://artifacts.apis.io/litmus/capabilities/litmus-capability-edges.yml
  title: Litmus Business Capability Map
  type: CapabilityMap
  url: capabilities/litmus-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/litmus/agentic-access/litmus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/litmus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/litmus/security/litmus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/litmus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/litmus/security/litmus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litmus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/litmus/authentication/litmus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/litmus-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/litmus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/litmus-com
- group: company
  title: ''
  type: Website
  url: https://www.litmus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.litmus.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.litmus.com/getting-started/test-your-email
- group: company
  title: ''
  type: Blog
  url: https://www.litmus.com/blog/
- group: operate
  title: ''
  type: Community
  url: https://litmus.com/community
- group: auth
  title: ''
  type: Authentication
  url: https://docs.litmus.com/oauth-integration-guide
- group: auth
  title: ''
  type: Authentication
  url: https://docs.litmus.com/oauth/web-application-flow
- group: docs
  href: https://artifacts.apis.io/litmus/json-schema/litmus-email-test-schema.json
  title: Litmus Email Test JSON Schema
  type: JSONSchema
  url: json-schema/litmus-email-test-schema.json
- group: design
  href: https://artifacts.apis.io/litmus/json-ld/litmus-context.jsonld
  title: Litmus JSON-LD Context
  type: JSONLD
  url: json-ld/litmus-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://www.litmus.com/integrations
created: '2025-01-01'
description: Email testing and analytics platform that allows developers and marketers to preview, test, and analyze email campaigns across multiple email clients and devices before sending.
finops:
- has_sources: true
  method: generated
  name: Litmus Finops
  primary_unit: ''
  service_category: Email Testing / Marketing Tools
  slug: litmus-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/litmus.png
json_schemas:
- name: Litmus Email Test
  property_count: 13
  slug: litmus-email-test
jsonld:
- class_count: 7
  name: Litmus Context
  property_count: 46
  slug: litmus-context
layout: provider
modified: '2026-05-19'
name: Litmus
nav: Providers
network: true
overview: 'Litmus publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analytics API, Campaigns API, Clients API, and 4 more. Tagged areas include Developer Tools, Email Testing, Marketing Tools, Quality Assurance, and Email.


  The Litmus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Litmus'' developer surface includes authentication, documentation, getting-started guide, engineering blog, and 16 more developer resources.'
plans:
- name: Litmus Plans Pricing
  plan_count: 7
  slug: litmus-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Litmus Rate Limits
  slug: litmus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Litmus — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: litmus-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.23
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 68.2
    developer_ergonomics: 39.5
    discoverability: 62.5
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 14.3
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/litmus/litmus-2026-06-20T184609.png
security:
- kind: authentication
  name: Litmus Authentication
  slug: litmus-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Litmus Domain Security
  slug: litmus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Litmus Trust Center
  slug: litmus-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: litmus
tags:
- Developer Tools
- Email Testing
- Marketing Tools
- Quality Assurance
- Email
website: https://www.litmus.com/
---
