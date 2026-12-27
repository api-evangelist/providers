---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public remote MCP server (streamable HTTP, stateless, server version 0.3.1, registry name ca.creditgps/canadian-credit) that calculates credit-card utilization, compares payment scenarios and estimate
  name: Credit GPS MCP Server
  slug: creditgps-mcp
artifact_total: 22
common:
- group: commercial
  href: https://artifacts.apis.io/creditgps-ca/plans/creditgps-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creditgps-ca-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/creditgps-ca/llms/creditgps-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creditgps-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/creditgps-ca/mcp/creditgps-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creditgps-ca-mcp.yml
- group: other
  href: https://artifacts.apis.io/creditgps-ca/hosts/creditgps-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creditgps-ca-hosts.yml
- group: build
  href: https://artifacts.apis.io/creditgps-ca/integrations/creditgps-ca-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/creditgps-ca-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/creditgps-ca/vendors/creditgps-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/creditgps-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/creditgps-ca/security/creditgps-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creditgps-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creditgps.ca/
- group: company
  title: ''
  type: Blog
  url: https://creditgps.ca/blog/
- group: start
  title: ''
  type: Login
  url: https://app.creditgps.ca/
- group: operate
  title: ''
  type: Support
  url: https://creditgps.ca/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creditgps.ca/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creditgps.ca/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/creditgps
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/creditgps.ca/
- group: commercial
  href: https://artifacts.apis.io/creditgps-ca/terms/creditgps-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/creditgps-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/creditgps-ca/privacy/creditgps-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/creditgps-ca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/creditgps-ca/eligibility/creditgps-ca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/creditgps-ca-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/creditgps-ca/ai-preferences/creditgps-ca-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/creditgps-ca-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/creditgps-ca/data-license/creditgps-ca-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/creditgps-ca-data-license.yml
created: '2026-11-04'
description: Credit GPS (Credit GPS Inc., creditgps.ca) is a Canadian credit-coaching app aimed especially at newcomers building a Canadian credit file. It connects to credit cards read-only through Plaid (statement balances, limits, due dates and reporting cycles), runs a utilization engine against the bureau-reporting cycle, and tells users exactly what to pay, on which card, by which date, with a forecast score lift and confidence band. Offered in 8 languages with a 14-day free trial, on the web (app.creditgps.ca) and Android; PIPEDA-aligned and Bill 96 compliant.
image: https://creditgps.ca/og-image.png
json_schemas:
- name: calculate_payoff_timeline
  property_count: 4
  slug: creditgps-ca-calculate-payoff-timeline-input
- name: compare_cards_for_purchase
  property_count: 3
  slug: creditgps-ca-compare-cards-for-purchase-input
- name: describe_credit_gps
  property_count: 0
  slug: creditgps-ca-describe-credit-gps-input
- name: estimate_close_card_impact
  property_count: 3
  slug: creditgps-ca-estimate-close-card-impact-input
- name: explain_canadian_credit_mechanics
  property_count: 1
  slug: creditgps-ca-explain-canadian-credit-mechanics-input
- name: explain_missed_payment
  property_count: 1
  slug: creditgps-ca-explain-missed-payment-input
- name: explain_retention_periods
  property_count: 0
  slug: creditgps-ca-explain-retention-periods-input
- name: explain_when_issuers_report
  property_count: 0
  slug: creditgps-ca-explain-when-issuers-report-input
- name: find_statement_close_date
  property_count: 2
  slug: creditgps-ca-find-statement-close-date-input
- name: get_credit_plan
  property_count: 4
  slug: creditgps-ca-get-credit-plan-input
- name: get_newcomer_credit_path
  property_count: 2
  slug: creditgps-ca-get-newcomer-credit-path-input
- name: get_next_move
  property_count: 3
  slug: creditgps-ca-get-next-move-input
- name: get_reported_snapshot
  property_count: 3
  slug: creditgps-ca-get-reported-snapshot-input
- name: get_statement_calendar
  property_count: 3
  slug: creditgps-ca-get-statement-calendar-input
- name: list_credit_building_products
  property_count: 1
  slug: creditgps-ca-list-credit-building-products-input
- name: Creditgps Ca Mcp Tools List
  property_count: 0
  slug: creditgps-ca-mcp-tools-list
- name: simulate_paydown
  property_count: 4
  slug: creditgps-ca-simulate-paydown-input
layout: provider
mcp_servers:
- description: Public remote MCP server from Credit GPS (registry name ca.creditgps/canadian-credit). Calculates credit-card utilization, payment scenarios and payoff timelines from figures the user supplies, plus C
  name: Credit GPS MCP Server
  slug: creditgps
modified: '2026-11-04'
name: Credit GPS
nav: Providers
network: true
overview: 'Credit GPS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit Score, Personal Finance, Fintech, and Canada.


  Credit GPS''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Credit GPS Plans Pricing
  plan_count: 2
  slug: creditgps-ca-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Credit GPS Rate Limits
  slug: creditgps-ca-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 24.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.08
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Credit GPS Domain Security
  slug: creditgps-ca-domain-security
  summary_line: TLSv1.3 · DMARC
slug: creditgps-ca
tags:
- Company
- Credit Score
- Personal Finance
- Fintech
- Canada
- Credit Cards
- Financial Education
website: https://creditgps.ca/
---
