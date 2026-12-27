---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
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
  score: 9.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, registry name com.choosemylo/mind-of-mylo-quotes, serverInfo mylo-insurance v1.19.5) that returns machine-learning-backed personal-lines insurance premium estimates
  name: Mind of Mylo Quotes MCP Server
  slug: mind-of-mylo-quotes-mcp
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/choosemylo-com/plans/choosemylo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/choosemylo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/choosemylo-com/conventions/choosemylo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/choosemylo-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/choosemylo-com/llms/choosemylo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/choosemylo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/choosemylo-com/mcp/choosemylo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/choosemylo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/choosemylo-com/hosts/choosemylo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/choosemylo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/choosemylo-com/vendors/choosemylo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/choosemylo-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://choosemylo.com/blog
- group: company
  title: ''
  type: Website
  url: https://choosemylo.com/
- group: auth
  href: https://artifacts.apis.io/choosemylo-com/security/choosemylo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/choosemylo-com-domain-security.yml
- group: company
  title: ''
  type: Newsroom
  url: https://choosemylo.com/news
- group: other
  title: ''
  type: Leadership
  url: https://choosemylo.com/leadership
- group: company
  title: ''
  type: About
  url: https://choosemylo.com/our-story
- group: company
  title: ''
  type: Careers
  url: https://choosemylo.com/careers
- group: operate
  title: ''
  type: Support
  url: https://choosemylo.com/contact
- group: company
  title: ''
  type: Partners
  url: https://choosemylo.com/partner-with-us
- group: other
  title: ''
  type: ResourceCenter
  url: https://choosemylo.com/resource-center
- group: agent
  title: ''
  type: LLMInfo
  url: https://choosemylo.com/llm-info
- group: other
  title: ''
  type: AIAssistant
  url: https://choosemylo.com/ai-assistant-quotes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://choosemylo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://choosemylo.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/choosemylo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mylo-insurance/
- group: other
  title: ''
  type: X
  url: https://x.com/choosemylo
- group: commercial
  href: https://artifacts.apis.io/choosemylo-com/terms/choosemylo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/choosemylo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/choosemylo-com/privacy/choosemylo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/choosemylo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/choosemylo-com/eligibility/choosemylo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/choosemylo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/choosemylo-com/ai-preferences/choosemylo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/choosemylo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/choosemylo-com/data-license/choosemylo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/choosemylo-com-data-license.yml
created: '2026-11-03'
description: Mylo (Mylo, LLC, d/b/a Mylo Insurance; ChooseMylo.com) is a Kansas City-area digital insurance brokerage and insurtech platform, founded in 2015 out of Lockton Companies and now backed by Group 1001. Its recommendation technology (Mind of Mylo) and licensed advisors help individuals and small businesses compare coverage from 100+ carriers across business, auto, home, life, pet and small group benefits insurance in all 50 U.S. states. Mylo publishes a remote MCP server (com.choosemylo/mind-of-mylo-quotes) in the official MCP Registry that returns machine-learning-backed insurance premium estimates inside AI assistants.
examples:
- key_count: 3
  name: Mylo Mcp Initialize Response
  slug: choosemylo-com-mcp-initialize-response
image: https://s3.us-west-2.amazonaws.com/static.choosemylo.com/assets/Homepage%2BThumbnail2new_tiny.png
json_schemas:
- name: get_auto_insurance_quote input
  property_count: 8
  slug: choosemylo-com-get-auto-insurance-quote-input
- name: get_auto_insurance_quote output
  property_count: 7
  slug: choosemylo-com-get-auto-insurance-quote-output
- name: get_bundle_insurance_quote input
  property_count: 6
  slug: choosemylo-com-get-bundle-insurance-quote-input
- name: get_bundle_insurance_quote output
  property_count: 7
  slug: choosemylo-com-get-bundle-insurance-quote-output
- name: get_home_insurance_quote input
  property_count: 8
  slug: choosemylo-com-get-home-insurance-quote-input
- name: get_home_insurance_quote output
  property_count: 8
  slug: choosemylo-com-get-home-insurance-quote-output
- name: Choosemylo Com Mcp Tools List
  property_count: 0
  slug: choosemylo-com-mcp-tools-list
layout: provider
mcp_servers:
- description: Mylo's official remote MCP server (registry name com.choosemylo/mind-of-mylo-quotes, serverInfo mylo-insurance "Mylo Insurance Quotes") returning machine-learning-backed personal-lines insurance premi
  name: Mind of Mylo Quotes MCP Server
  slug: mind-of-mylo-quotes-mcp-server
modified: '2026-11-03'
name: Mylo
nav: Providers
network: true
overview: 'Mylo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Insurance Brokerage, and Small Business.


  Mylo''s developer surface includes engineering blog, support, and 26 more developer resources.'
plans:
- name: Mylo Plans Pricing
  plan_count: 1
  slug: choosemylo-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Mylo Rate Limits
  slug: choosemylo-com-rate-limits
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 25.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.38
  coverage:
    artifact_dirs: 23
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 16.3
    developer_ergonomics: 16.3
    discoverability: 78.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/choosemylo-com/choosemylo-com-2026-12-08T195957.png
security:
- kind: authentication
  name: Mylo Authentication
  slug: choosemylo-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Mylo Domain Security
  slug: choosemylo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: choosemylo-com
tags:
- Company
- Insurance
- Insurtech
- Insurance Brokerage
- Small Business
- Quotes
- MCP
website: https://choosemylo.com/
---
