---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cork & Curve Agentic Access
  operation_count: 12
  slug: corkandcurve-com-agentic-access
  summary_line: 12 operations
api_count: 2
apis:
- description: Remote streamable-HTTP Model Context Protocol server (registry name com.corkandcurve/wine-travel) exposing the same wine travel data as tools (search_places, place, plan_day, festivals, experiences, s
  name: Cork & Curve MCP Server
  slug: mcp-server
- baseURL: https://corkandcurve.com
  baseurl_source: declared
  conformant_ops: 0
  description: The bookable API from Cork & Curve — 3 operation(s) for bookable.
  name: Cork & Curve Bookable API
  slug: corkandcurve-com-bookable-api
- baseURL: https://corkandcurve.com
  baseurl_source: declared
  conformant_ops: 0
  description: The festivals API from Cork & Curve — 1 operation(s) for festivals.
  name: Cork & Curve Festivals API
  slug: corkandcurve-com-festivals-api
- baseURL: https://corkandcurve.com
  baseurl_source: declared
  conformant_ops: 0
  description: The meta API from Cork & Curve — 1 operation(s) for meta.
  name: Cork & Curve Meta API
  slug: corkandcurve-com-meta-api
- baseURL: https://corkandcurve.com
  baseurl_source: declared
  conformant_ops: 0
  description: The places API from Cork & Curve — 6 operation(s) for places.
  name: Cork & Curve Places API
  slug: corkandcurve-com-places-api
- baseURL: https://corkandcurve.com
  baseurl_source: declared
  conformant_ops: 0
  description: The site API from Cork & Curve — 1 operation(s) for site.
  name: Cork & Curve Site API
  slug: corkandcurve-com-site-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/corkandcurve-com/capabilities/corkandcurve-com-capability-edges.yml
  title: Cork & Curve Business Capability Map
  type: CapabilityMap
  url: capabilities/corkandcurve-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/corkandcurve-com/agentic-access/corkandcurve-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corkandcurve-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/corkandcurve-com/rate-limits/corkandcurve-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corkandcurve-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corkandcurve-com/plans/corkandcurve-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corkandcurve-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corkandcurve-com/rules/corkandcurve-com-rules.yml
  title: ''
  type: Spectral
  url: rules/corkandcurve-com-rules.yml
- group: design
  href: https://artifacts.apis.io/corkandcurve-com/json-ld/corkandcurve-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corkandcurve-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/corkandcurve-com/vocabulary/corkandcurve-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corkandcurve-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corkandcurve-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corkandcurve-com/data-model/corkandcurve-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corkandcurve-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/corkandcurve-com/conventions/corkandcurve-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corkandcurve-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corkandcurve-com/security/corkandcurve-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/corkandcurve-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corkandcurve-com/authentication/corkandcurve-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corkandcurve-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/corkandcurve-com/lifecycle/corkandcurve-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corkandcurve-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corkandcurve-com/errors/corkandcurve-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corkandcurve-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corkandcurve-com/conformance/corkandcurve-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corkandcurve-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/corkandcurve-com/overlays/corkandcurve-com-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/corkandcurve-com-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/corkandcurve-com/llms/corkandcurve-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corkandcurve-com-llms.txt
- group: build
  href: https://artifacts.apis.io/corkandcurve-com/mcp/corkandcurve-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/corkandcurve-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corkandcurve-com/mcp/corkandcurve-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corkandcurve-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/corkandcurve-com/well-known/corkandcurve-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corkandcurve-com-security.txt
- group: agent
  href: https://artifacts.apis.io/corkandcurve-com/well-known/corkandcurve-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corkandcurve-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/corkandcurve-com/hosts/corkandcurve-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corkandcurve-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/corkandcurve-com/vendors/corkandcurve-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corkandcurve-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/corkandcurve-com/security/corkandcurve-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corkandcurve-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corkandcurve-com/security/corkandcurve-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corkandcurve-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corkandcurve.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corkandcurve.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corkandcurve.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://corkandcurve.com/contact/
- group: commercial
  href: https://artifacts.apis.io/corkandcurve-com/terms/corkandcurve-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corkandcurve-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corkandcurve-com/privacy/corkandcurve-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corkandcurve-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/corkandcurve-com/ai-preferences/corkandcurve-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corkandcurve-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corkandcurve-com/data-license/corkandcurve-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corkandcurve-com-data-license.yml
created: '2026-11-04'
description: Cork & Curve (corkandcurve.com) is a UK-based wine and spirits travel publication run by a small editorial desk. It publishes region guides to the world's great wine regions across France, Italy, Spain, Germany, Portugal, Greece, Austria, Hungary, Croatia, England, Georgia, Slovenia and Switzerland, covering vineyards, tasting rooms, wine bars, wine tours, festivals, signature wines, grapes and cheeses. It was surfaced through the MCP registry, and the pre-flight probe found an MCP document at corkandcurve.com/mcp.
image: https://corkandcurve.com/img/og-home.jpg
jsonld:
- class_count: 2
  name: Corkandcurve Com Context
  property_count: 6
  slug: corkandcurve-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at corkandcurve.com; 10 tools listed.
  name: Cork & Curve MCP Server
  slug: cork-curve-mcp-server
modified: '2026-11-04'
name: Cork & Curve
nav: Providers
network: true
overview: 'Cork & Curve publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bookable API, Festivals API, Meta API, and 3 more. Tagged areas include Company, Wine, Travel, Travel Guides, and Publishing.


  The Cork & Curve catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cork & Curve''s developer surface includes authentication, support, and 31 more developer resources.'
plans:
- name: Cork & Curve Plans Pricing
  plan_count: 1
  slug: corkandcurve-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Cork & Curve Rate Limits
  slug: corkandcurve-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Cork & Curve API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: corkandcurve-com-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 45.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.73
  coverage:
    artifact_dirs: 31
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 50.6
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Cork & Curve Authentication
  slug: corkandcurve-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cork & Curve Domain Security
  slug: corkandcurve-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cork & Curve Vulnerability Disclosure
  slug: corkandcurve-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: book-a-wine-trip
  slug: corkandcurve-com-book-a-wine-trip
  url: https://artifacts.apis.io/corkandcurve-com/skills/corkandcurve-com-book-a-wine-trip.md
- name: find-wine-venues
  slug: corkandcurve-com-find-wine-venues
  url: https://artifacts.apis.io/corkandcurve-com/skills/corkandcurve-com-find-wine-venues.md
- name: plan-a-wine-day
  slug: corkandcurve-com-plan-a-wine-day
  url: https://artifacts.apis.io/corkandcurve-com/skills/corkandcurve-com-plan-a-wine-day.md
slug: corkandcurve-com
tags:
- Company
- Wine
- Travel
- Travel Guides
- Publishing
- Food and Beverage
- MCP
website: https://corkandcurve.com/
---
