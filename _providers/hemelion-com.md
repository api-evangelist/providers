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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public contracts for native deterministic Clarity and MindScan maps, methodology, research releases, and AI discovery.
  name: Hemelion Public AI and Evidence API
  slug: hemelion-public-ai-and-evidence-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hemelion-com/plans/hemelion-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hemelion-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hemelion-com/vocabulary/hemelion-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hemelion-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hemelion-com/conformance/hemelion-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hemelion-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hemelion-com/llms/hemelion-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hemelion-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hemelion-com/mcp/hemelion-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hemelion-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hemelion-com/well-known/hemelion-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hemelion-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hemelion-com/hosts/hemelion-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hemelion-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hemelion-com/vendors/hemelion-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hemelion-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hemelion.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.hemelion.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hemelion.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hemelion.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.hemelion.com/press
- group: auth
  href: https://artifacts.apis.io/hemelion-com/security/hemelion-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hemelion-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hemelion.com/
created: '2026-11-11'
description: Hemelion provides a platform that helps teams decide what to test next by turning self‑reported decisions or episodes into actionable test directions. Users can preview limited reports for free and purchase full reports for $9.90 USD. The service focuses on improving product development workflows through data‑driven testing guidance.
image: https://www.hemelion.com/og-image-v2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.hemelion.com.
  name: Hemelion MCP Server
  slug: hemelion-com-mcp-yml
modified: '2026-11-11'
name: Hemelion
nav: Providers
network: true
overview: 'Hemelion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Testing, Platform, Decision-Making, Product Development, and Software-as-a-Service.


  Hemelion''s developer surface includes support, pricing, and 13 more developer resources.'
plans:
- name: Hemelion Plans Pricing
  plan_count: 3
  slug: hemelion-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 16.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 50.3
    catalog_earned_first_party: 12.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hemelion Domain Security
  slug: hemelion-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hemelion-com
tags:
- Testing
- Platform
- Decision-Making
- Product Development
- Software-as-a-Service
website: https://hemelion.com/
---
