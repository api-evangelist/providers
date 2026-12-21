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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: LineItemLynx Agentic Access
  operation_count: 3
  slug: lineitemlynx-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.lineitemlynx.com
  baseurl_source: declared
  description: The Health API from LineItemLynx, for health.
  name: LineItemLynx Health API
  slug: lineitemlynx-com-health-api
- baseURL: https://api.lineitemlynx.com
  baseurl_source: declared
  description: The Usage API from LineItemLynx, for usage.
  name: LineItemLynx Usage API
  slug: lineitemlynx-com-usage-api
- baseURL: https://api.lineitemlynx.com
  baseurl_source: declared
  description: The Verify API from LineItemLynx, for verify.
  name: LineItemLynx Verify API
  slug: lineitemlynx-com-verify-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/lineitemlynx-com/agentic-access/lineitemlynx-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lineitemlynx-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/rules/lineitemlynx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lineitemlynx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/conventions/lineitemlynx-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lineitemlynx-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/conventions/lineitemlynx-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lineitemlynx-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lineitemlynx-com/authentication/lineitemlynx-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lineitemlynx-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/errors/lineitemlynx-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lineitemlynx-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lineitemlynx-com/conformance/lineitemlynx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lineitemlynx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lineitemlynx-com/llms/lineitemlynx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lineitemlynx-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lineitemlynx-com/hosts/lineitemlynx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lineitemlynx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lineitemlynx-com/vendors/lineitemlynx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lineitemlynx-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://lineitemlynx.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/lineitemlynx-com/security/lineitemlynx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lineitemlynx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lineitemlynx.com
- group: docs
  title: ''
  type: Documentation
  url: https://lineitemlynx.com/commercial-openapi.json
- group: operate
  title: ''
  type: Support
  url: mailto:remy@lineitemlynx.com
- group: commercial
  title: ''
  type: Pricing
  url: https://lineitemlynx.com/#pricing
created: '2026-12-12'
description: LineItemLynx provides a verification service for purchase orders in US businesses. It accepts draft USD purchase orders and reference catalogs, then checks line items against approved prices, quantity limits, and order history. The API flags discrepancies for review before ERP entry, supporting a sandbox with customer keys and credit‑based verification. It offers a prepaid credit pack ($10 for 100 verifications) and integrates with AWS Marketplace in private development.
layout: provider
modified: '2026-12-12'
name: LineItemLynx
nav: Providers
network: true
overview: 'LineItemLynx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Usage API, and Verify API. Tagged areas include Purchase Order Verification and AWS Marketplace.


  The LineItemLynx catalog on APIs.io includes 1 Spectral governance ruleset.


  LineItemLynx''s developer surface includes authentication, API reference, documentation, support, pricing, and 11 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: LineItemLynx API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: lineitemlynx-com-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LineItemLynx Authentication
  slug: lineitemlynx-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LineItemLynx Domain Security
  slug: lineitemlynx-com-domain-security
  summary_line: TLSv1.3
slug: lineitemlynx-com
tags:
- Purchase Order Verification
- AWS Marketplace
website: https://lineitemlynx.com
---
