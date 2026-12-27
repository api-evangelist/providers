---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    error_semantics: verified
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: GitClear Agentic Access
  operation_count: 18
  slug: gitclear-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 1
apis:
- baseURL: https://www.gitclear.com/api/v1
  baseurl_source: declared
  description: The API Tokens API from GitClear — 1 operation(s) for api tokens.
  name: GitClear API Tokens API
  slug: gitclear-api-tokens-api
- baseURL: https://www.gitclear.com/api/v1
  baseurl_source: declared
  description: The Code Introspection API from GitClear — 1 operation(s) for code introspection.
  name: GitClear Code Introspection API
  slug: gitclear-code-introspection-api
- baseURL: https://www.gitclear.com/api/v1
  baseurl_source: declared
  description: The Data Audit API from GitClear — 1 operation(s) for data audit.
  name: GitClear Data Audit API
  slug: gitclear-data-audit-api
- baseURL: https://www.gitclear.com/api/v1
  baseurl_source: declared
  description: The Developers API from GitClear — 4 operation(s) for developers.
  name: GitClear Developers API
  slug: gitclear-developers-api
- baseURL: https://www.gitclear.com/api/v1
  baseurl_source: declared
  description: The Imports API from GitClear — 1 operation(s) for imports.
  name: GitClear Imports API
  slug: gitclear-imports-api
- baseURL: https://www.gitclear.com/api/v1
  baseurl_source: declared
  description: The Releases API from GitClear — 1 operation(s) for releases.
  name: GitClear Releases API
  slug: gitclear-releases-api
- baseURL: https://www.gitclear.com/api/v1
  baseurl_source: declared
  description: The Reports API from GitClear — 2 operation(s) for reports.
  name: GitClear Reports API
  slug: gitclear-reports-api
- baseURL: https://www.gitclear.com/api/v1
  baseurl_source: declared
  description: The Teams API from GitClear — 2 operation(s) for teams.
  name: GitClear Teams API
  slug: gitclear-teams-api
artifact_total: 26
collections:
- collection_type: open
  name: GitClear Public API Tokens API
  slug: open-gitclear-api-tokens-api
- collection_type: open
  name: GitClear Public API Tokens Code Introspection API
  slug: open-gitclear-code-introspection-api
- collection_type: open
  name: GitClear Public API Tokens Data Audit API
  slug: open-gitclear-data-audit-api
- collection_type: open
  name: GitClear Public API Tokens Developers API
  slug: open-gitclear-developers-api
- collection_type: open
  name: GitClear Public API Tokens Imports API
  slug: open-gitclear-imports-api
- collection_type: open
  name: GitClear Public API Tokens Releases API
  slug: open-gitclear-releases-api
- collection_type: open
  name: GitClear Public API Tokens Reports API
  slug: open-gitclear-reports-api
- collection_type: open
  name: GitClear Public API Tokens Teams API
  slug: open-gitclear-teams-api
- collection_type: open
  name: GitClear Public API
  slug: open-gitclear
common:
- group: other
  href: https://artifacts.apis.io/gitclear/capabilities/gitclear-capability-edges.yml
  title: GitClear Business Capability Map
  type: CapabilityMap
  url: capabilities/gitclear-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gitclear/agentic-access/gitclear-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gitclear-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gitclear/security/gitclear-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gitclear-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gitclear/security/gitclear-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gitclear-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gitclear/security/gitclear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitclear-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gitclear/authentication/gitclear-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitclear-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gitclear
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gitclear
- group: company
  title: ''
  type: Website
  url: https://www.gitclear.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.gitclear.com/api_reference
- group: commercial
  href: https://artifacts.apis.io/gitclear/plans/gitclear-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitclear-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gitclear/rate-limits/gitclear-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitclear-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gitclear/finops/gitclear-finops.yml
  title: ''
  type: FinOps
  url: finops/gitclear-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gitclear.com/blog
- group: other
  href: https://artifacts.apis.io/gitclear/compliance/gitclear-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gitclear-compliance.yml
created: '2026-06-21'
description: GitClear provides code and commit analytics for engineering teams, centered on its Diff Delta metric (formerly Line Impact) that scores durable code change beyond raw lines. Its public REST API exposes repositories, commits/data audits, Diff Delta reports, and developer management so teams can pull research-backed productivity and AI-ROI metrics programmatically.
finops:
- has_sources: true
  method: generated
  name: GitClear Finops
  primary_unit: ''
  service_category: Developer Tools and Analytics
  slug: gitclear-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gitclear.png
layout: provider
modified: '2026-06-21'
name: GitClear
nav: Providers
network: true
overview: 'GitClear publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API Tokens API, Code Introspection API, Data Audit API, and 5 more. Tagged areas include Code Analytics, Commit Analytics, Developer Productivity, Diff Delta, and Engineering Metrics.


  The GitClear catalog on APIs.io includes 1 Spectral governance ruleset.


  GitClear''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: GitClear Plans Pricing
  plan_count: 4
  slug: gitclear-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: GitClear Rate Limits
  slug: gitclear-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: GitClear API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: gitclear-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 52.5
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gitclear/gitclear-2026-07-25T215835.png
security:
- kind: authentication
  name: GitClear Authentication
  slug: gitclear-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GitClear Domain Security
  slug: gitclear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GitClear Vulnerability Disclosure
  slug: gitclear-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: GitClear Trust Center
  slug: gitclear-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: gitclear
tags:
- Code Analytics
- Commit Analytics
- Developer Productivity
- Diff Delta
- Engineering Metrics
website: https://www.gitclear.com
---
