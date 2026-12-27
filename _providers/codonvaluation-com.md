---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, read-only remote MCP server (Streamable HTTP, registry name com.codonvaluation.mcp/codon-valuation) that returns indicative US 409A common stock and UK EMI ordinary share value ranges from cap t
  name: Codon Valuation MCP Server
  slug: codon-valuation-mcp
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/codonvaluation-com/plans/codonvaluation-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codonvaluation-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codonvaluation-com/conventions/codonvaluation-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codonvaluation-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/codonvaluation-com/authentication/codonvaluation-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codonvaluation-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/codonvaluation-com/lifecycle/codonvaluation-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/codonvaluation-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codonvaluation-com/lifecycle/codonvaluation-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codonvaluation-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/codonvaluation-com/llms/codonvaluation-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codonvaluation-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/codonvaluation-com/mcp/codonvaluation-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codonvaluation-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/codonvaluation-com/hosts/codonvaluation-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codonvaluation-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/codonvaluation-com/vendors/codonvaluation-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codonvaluation-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/codonvaluation-com/security/codonvaluation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codonvaluation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codonvaluation.com/
- group: docs
  title: ''
  type: Guides
  url: https://www.codonvaluation.com/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codonvaluation.com/privacy
- group: commercial
  href: https://artifacts.apis.io/codonvaluation-com/terms/codonvaluation-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codonvaluation-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codonvaluation-com/privacy/codonvaluation-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codonvaluation-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codonvaluation-com/eligibility/codonvaluation-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codonvaluation-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/codonvaluation-com/data-license/codonvaluation-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codonvaluation-com-data-license.yml
created: '2026-11-04'
description: Codon Valuation Advisors LLC (codonvaluation.com) is an independent valuation firm that values the shares of private life science and technology companies for equity compensation. It prepares IRC 409A valuations for US option grants and HMRC valuations for UK share schemes, including Enterprise Management Incentive (EMI) Actual and Unrestricted Market Value reports with VAL231 support, plus cross-border EMI and 409A engagements. Its team includes UK Chartered Accountants (ACA) and AICPA ABV-credentialed professionals. The site publishes valuation guides, a free estimate tool and a quote request form; no public API or developer documentation was found on the site (the record was harvested from the MCP registry).
examples:
- key_count: 3
  name: Codon Valuation Advisors Mcp Initialize
  slug: codonvaluation-com-mcp-initialize
- key_count: 3
  name: Codon Valuation Advisors Mcp Tools List
  slug: codonvaluation-com-mcp-tools-list
image: https://www.codonvaluation.com/assets/og-cover.png
json_schemas:
- name: Estimate 409A common stock value
  property_count: 17
  slug: codonvaluation-com-estimate-409a-value-input
- name: Estimate UK EMI ordinary share value
  property_count: 17
  slug: codonvaluation-com-estimate-emi-share-value-input
- name: Get formal valuation requirements
  property_count: 1
  slug: codonvaluation-com-get-formal-valuation-info-input
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.codonvaluation.com over streamable HTTP; 3 tools listed.
  name: Codon Valuation MCP Server
  slug: codon-valuation-mcp-server
modified: '2026-11-04'
name: Codon Valuation Advisors
nav: Providers
network: true
overview: 'Codon Valuation Advisors is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Valuation, 409A, and Equity Compensation.


  Codon Valuation Advisors'' developer surface includes authentication and 16 more developer resources.'
plans:
- name: Codon Valuation Advisors Plans Pricing
  plan_count: 1
  slug: codonvaluation-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Codon Valuation Advisors Rate Limits
  slug: codonvaluation-com-rate-limits
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 27.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.64
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 22.1
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Codon Valuation Advisors Authentication
  slug: codonvaluation-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Codon Valuation Advisors Domain Security
  slug: codonvaluation-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codonvaluation-com
tags:
- Company
- Financial Services
- Valuation
- 409A
- Equity Compensation
- UK EMI
- Life Sciences
- Startups
website: https://www.codonvaluation.com/
---
