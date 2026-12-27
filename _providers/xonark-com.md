---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Xonark Agentic Access
  operation_count: 36
  slug: xonark-com-agentic-access
  summary_line: 36 operations · 14 acting
api_count: 1
apis:
- description: Public website/blog discovery and estimate-only calculator surfaces for Xonark/Xona content.
  name: Public Content and Calculator Discovery API
  slug: public-content-and-calculator-discovery-api
- baseURL: https://book.xonark.com
  baseurl_source: declared
  description: The Auth.md API from Xonark, for auth.md.
  name: Xonark Auth.md API
  slug: xonark-com-auth-md-api
- baseURL: https://book.xonark.com
  baseurl_source: declared
  description: The Mcp API from Xonark, for mcp.
  name: Xonark MCP API
  slug: xonark-com-mcp-api
- baseURL: https://book.xonark.com
  baseurl_source: declared
  description: The Public API from Xonark, for public.
  name: Xonark Public API
  slug: xonark-com-public-api
- baseURL: https://book.xonark.com
  baseurl_source: declared
  description: The .well Known API from Xonark, for .well known.
  name: Xonark .well Known API
  slug: xonark-com-well-known-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/xonark-com/capabilities/xonark-com-capability-edges.yml
  title: Xonark Business Capability Map
  type: CapabilityMap
  url: capabilities/xonark-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xonark-com/agentic-access/xonark-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xonark-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xonark-com/plans/xonark-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xonark-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xonark-com/rules/xonark-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xonark-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xonark-com/json-ld/xonark-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xonark-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/xonark-com/vocabulary/xonark-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xonark-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xonark-com/data-model/xonark-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xonark-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/xonark-com/errors/xonark-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xonark-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xonark-com/conformance/xonark-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xonark-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xonark-com/llms/xonark-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xonark-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/xonark-com/mcp/xonark-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xonark-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/xonark-com/well-known/xonark-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xonark-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/xonark-com/hosts/xonark-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xonark-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xonark-com/vendors/xonark-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xonark-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://xonark.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Xonark
- group: operate
  title: ''
  type: ChangeLog
  url: https://xonark.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://xonark.com/xona-lps
- group: auth
  href: https://artifacts.apis.io/xonark-com/security/xonark-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xonark-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xonark.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.xonark.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://xonark.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xonark.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xonark.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://xonark.com/contact
created: '2026-11-29'
description: Xonark provides a Leakage Prevention System (LPS) for dental practices, helping them stop patient leaks both before and after appointments. Their platform offers tools for findability, scheduling, AI assistants, and integrates with practice management systems to improve patient acquisition and retention. Xonark aims to reduce missed calls, no‑shows, and overdue recalls, delivering actionable insights and automation to boost practice revenue and efficiency.
image: https://xonark.com/social/xona-og-default-1200x630.png
json_schemas:
- name: Action
  property_count: 0
  slug: xonark-com-action
- name: PracticeRow
  property_count: 13
  slug: xonark-com-practice-row
- name: Practice
  property_count: 0
  slug: xonark-com-practice
jsonld:
- class_count: 3
  name: Xonark Com Context
  property_count: 16
  slug: xonark-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at xonark.com.
  name: Xonark MCP Server
  slug: xonark-com-mcp-yml
modified: '2026-11-29'
name: Xonark
nav: Providers
network: true
overview: 'Xonark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth.md API, MCP API, Public API, and 2 more. Tagged areas include Dental clinics, Leakage Prevention, Appointment Scheduling, and Practice integration.


  The Xonark catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Xonark''s developer surface includes changelog, getting-started guide, engineering blog, pricing, support, and 20 more developer resources.'
plans:
- name: Xonark Plans Pricing
  plan_count: 3
  slug: xonark-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Xonark API Rules
  rule_count: 42
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 8
  slug: xonark-com-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.84
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 16.3
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Xonark Domain Security
  slug: xonark-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: xonark-com
tags:
- Dental clinics
- Leakage Prevention
- Appointment Scheduling
- Practice integration
website: https://xonark.com/
---
