---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Pactman Agentic Access
  operation_count: 2
  slug: pactman-org-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://entities.pactman.org
  baseurl_source: declared
  description: Look up U.S. nonprofits by EIN and access IRS and OFAC data.
  name: Nonprofit Check Plus API
  slug: nonprofit-check-plus
- description: Remote Streamable HTTP MCP server to look up U.S. nonprofits by EIN and access IRS and OFAC data (registry name org.pactman/nonprofit-check-plus).
  name: Nonprofit Check Plus MCP
  slug: nonprofit-check-plus-mcp
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/pactman-org/agentic-access/pactman-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pactman-org-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pactman-org/rate-limits/pactman-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pactman-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pactman-org/plans/pactman-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pactman-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pactman-org/rules/pactman-org-rules.yml
  title: ''
  type: Spectral
  url: rules/pactman-org-rules.yml
- group: design
  href: https://artifacts.apis.io/pactman-org/json-ld/pactman-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pactman-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/pactman-org/vocabulary/pactman-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pactman-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pactman-org/data-model/pactman-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pactman-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/pactman-org/errors/pactman-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pactman-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pactman-org/conformance/pactman-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pactman-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pactman-org/well-known/pactman-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pactman-org-well-known.yml
- group: build
  href: https://artifacts.apis.io/pactman-org/integrations/pactman-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pactman-org-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/pactman-org/authentication/pactman-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pactman-org-authentication.yml
- group: other
  href: https://artifacts.apis.io/pactman-org/hosts/pactman-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pactman-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/pactman-org/vendors/pactman-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pactman-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pactman.org/blog/terms-of-services/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pactman.org/blog/privacy-policy-2/
- group: company
  title: ''
  type: Blog
  url: https://blog.pactman.org/
- group: auth
  href: https://artifacts.apis.io/pactman-org/security/pactman-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pactman-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pactman.org/nonprofitcheckplus-api/landing
- group: docs
  title: ''
  type: Documentation
  url: https://pactman.org/nonprofitcheckplus-api/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pactman.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pactman.org/register-developer
created: '2026-11-22'
description: Pactman provides the Nonprofit Check Plus API, which lets users look up U.S. nonprofits by EIN and access IRS and OFAC data. The REST API offers single and bulk EIN lookups authenticated with a Bearer API key, and Pactman also runs a remote Model Context Protocol server so agents can perform the same nonprofit checks, with free and paid plans published on its pricing page.
image: https://pactman.org/assets/images/social-media-logo-bordered.png
json_schemas:
- name: BulkNonprofitResponse
  property_count: 6
  slug: pactman-org-bulk-nonprofit-response
- name: SingleNonprofitResponse
  property_count: 6
  slug: pactman-org-single-nonprofit-response
jsonld:
- class_count: 4
  name: Pactman Org Context
  property_count: 52
  slug: pactman-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pactman.org requiring OAuth.
  name: Pactman Nonprofit Check Plus MCP
  slug: pactman-nonprofit-check-plus-mcp
modified: '2026-12-23'
name: Pactman
nav: Providers
network: true
overview: 'Pactman publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Nonprofit Check Plus API, and 1 more. Tagged areas include Company, Non-Profit, Verification, Compliance, and Nonprofit Data.


  The Pactman catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pactman''s developer surface includes authentication, engineering blog, documentation, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Pactman Plans Pricing
  plan_count: 3
  slug: pactman-org-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Pactman Rate Limits
  slug: pactman-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Pactman API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: pactman-org-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 37.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pactman Authentication
  slug: pactman-org-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pactman Domain Security
  slug: pactman-org-domain-security
  summary_line: TLSv1.3
slug: pactman-org
tags:
- Company
- Non-Profit
- Verification
- Compliance
- Nonprofit Data
- IRS
- OFAC
- MCP
website: https://pactman.org/nonprofitcheckplus-api/landing
---
