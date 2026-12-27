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
- acting_count: 2
  human_in_the_loop: 0
  name: Kameleoon Agentic Access
  operation_count: 5
  slug: kameleoon-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: Kameleoon Automation API (REST) for programmatically managing experiments, feature flags, and configuration. Limited to roughly a dozen calls per minute per account.
  name: Kameleoon Automation API
  slug: kameleoon-automation-api
- description: Kameleoon Data API (REST) for high-volume server-to-server data exchange — visitor data, custom data, and offline conversions. Designed for millions of calls per minute.
  name: Kameleoon Data API
  slug: kameleoon-data-api
- description: Kameleoon Product Recommendation API (REST) for managing product catalogs and serving AI-driven recommendations.
  name: Kameleoon Product Recommendation API
  slug: kameleoon-recommendation-api
- baseURL: https://api.kameleoon.com/automation/v1
  baseurl_source: declared
  description: Manage Kameleoon experiments.
  name: Kameleoon Experiments API
  slug: kameleoon-experiments-api
- baseURL: https://api.kameleoon.com/automation/v1
  baseurl_source: declared
  description: Manage Kameleoon personalizations.
  name: Kameleoon Personalizations API
  slug: kameleoon-personalizations-api
- baseURL: https://api.kameleoon.com/automation/v1
  baseurl_source: declared
  description: OAuth 2.0 authorization and token endpoints.
  name: Kameleoon O Auth API
  slug: kameleoon-oauth-api
artifact_total: 20
collections:
- collection_type: open
  name: Kameleoon Automation Experiments API
  slug: open-kameleoon-experiments-api
- collection_type: open
  name: Kameleoon Automation Experiments OAuth API
  slug: open-kameleoon-oauth-api
- collection_type: open
  name: Kameleoon Automation Experiments Personalizations API
  slug: open-kameleoon-personalizations-api
- collection_type: open
  name: Kameleoon Automation API
  slug: open-kameleoon
common:
- group: other
  href: https://artifacts.apis.io/kameleoon/capabilities/kameleoon-capability-edges.yml
  title: Kameleoon Business Capability Map
  type: CapabilityMap
  url: capabilities/kameleoon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kameleoon/agentic-access/kameleoon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kameleoon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kameleoon/security/kameleoon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kameleoon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kameleoon/security/kameleoon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kameleoon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kameleoon/authentication/kameleoon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kameleoon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kameleoon/scopes/kameleoon-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kameleoon-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kameleoon
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kameleoon
- group: company
  title: ''
  type: Website
  url: https://www.kameleoon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kameleoon.com/apis/automation-api/
- group: commercial
  href: https://artifacts.apis.io/kameleoon/plans/kameleoon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kameleoon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kameleoon/rate-limits/kameleoon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kameleoon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kameleoon/finops/kameleoon-finops.yml
  title: ''
  type: FinOps
  url: finops/kameleoon-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.kameleoon.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.kameleoon.com/blog
created: '2026-05-08'
description: Kameleoon is an experimentation, personalization, feature flag, and AI-driven optimization platform for product and marketing teams.
finops:
- has_sources: true
  method: generated
  name: Kameleoon Finops
  primary_unit: ''
  service_category: A/B Testing
  slug: kameleoon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kameleoon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.kameleoon.com over HTTP.
  name: Kameleoon MCP Server
  slug: kameleoon
modified: '2026-05-08'
name: Kameleoon
nav: Providers
network: true
overview: 'Kameleoon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Experiments API, Personalizations API, O Auth API, and 3 more. Tagged areas include Experimentation, A/B Testing, Personalization, Feature Flags, and Artificial Intelligence.


  The Kameleoon catalog on APIs.io includes 1 Spectral governance ruleset.


  Kameleoon''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Kameleoon Plans Pricing
  plan_count: 1
  slug: kameleoon-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Kameleoon Rate Limits
  slug: kameleoon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Kameleoon API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: kameleoon-rules
scopes:
- name: Kameleoon Scopes
  scope_count: 0
  slug: kameleoon-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.24
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 50.9
    developer_ergonomics: 14.0
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kameleoon/kameleoon-2026-06-20T183912.png
security:
- kind: authentication
  name: Kameleoon Authentication
  slug: kameleoon-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Kameleoon Domain Security
  slug: kameleoon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kameleoon Trust Center
  slug: kameleoon-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: kameleoon
tags:
- Experimentation
- A/B Testing
- Personalization
- Feature Flags
- Artificial Intelligence
website: https://www.kameleoon.com/
---
