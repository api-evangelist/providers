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
  band: human-only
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/taxgpt/plans/taxgpt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taxgpt-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/taxgpt/llms/taxgpt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taxgpt-llms.txt
- group: auth
  href: https://artifacts.apis.io/taxgpt/well-known/taxgpt-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taxgpt-support-security.txt
- group: agent
  href: https://artifacts.apis.io/taxgpt/well-known/taxgpt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taxgpt-well-known.yml
- group: other
  href: https://artifacts.apis.io/taxgpt/hosts/taxgpt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/taxgpt-hosts.yml
- group: build
  href: https://artifacts.apis.io/taxgpt/integrations/taxgpt-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/taxgpt-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/taxgpt/vendors/taxgpt-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/taxgpt-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.taxgpt.com/team/kashif-ali
- group: docs
  title: ''
  type: Documentation
  url: https://dev.taxgpt.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TaxGPT
- group: company
  title: ''
  type: Website
  url: https://www.taxgpt.com
- group: company
  title: ''
  type: Blog
  url: https://www.taxgpt.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.taxgpt.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.taxgpt.com/login
- group: start
  title: ''
  type: SignUp
  url: https://www.taxgpt.com/demo
- group: operate
  title: ''
  type: Support
  url: https://support.taxgpt.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taxgpt.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taxgpt.com/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.taxgpt.com/security
- group: company
  title: ''
  type: About
  url: https://www.taxgpt.com/about
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AskTaxGPT
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taxgpt
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AskTaxGPT
- group: auth
  href: https://artifacts.apis.io/taxgpt/security/taxgpt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taxgpt-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taxgpt/security/taxgpt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxgpt-domain-security.yml
created: '2026-12-24'
description: TaxGPT is a San Francisco-based, Y Combinator-backed AI tax assistant for accountants, tax professionals, businesses, financial advisors and individuals. Its platform automates tax research with cited answers, tax preparation and planning, memo drafting, tax document analysis and client management in one workspace, alongside agentic offerings such as Agent Andrew and an AI operating system for tax firms. No public developer API is documented on its site.
image: https://cdn.prod.website-files.com/661ff9b7c00e059c1adbb000/6afb266e29d425c09a4fcb65_ai-tax-assistant-for-tax-professionals.webp
layout: provider
modified: '2026-12-24'
name: TaxGPT
nav: Providers
network: true
overview: 'TaxGPT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, Artificial Intelligence, Accounting, and Tax Research.


  TaxGPT''s developer surface includes documentation, engineering blog, pricing, signup flow, support, YouTube channel, and 19 more developer resources.'
plans:
- name: TaxGPT Plans Pricing
  plan_count: 3
  slug: taxgpt-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: TaxGPT Rate Limits
  slug: taxgpt-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 23.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.49
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TaxGPT Domain Security
  slug: taxgpt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TaxGPT Trust Center
  slug: taxgpt-trust-center
  summary_line: trust center published
slug: taxgpt
tags:
- Company
- Tax
- Artificial Intelligence
- Accounting
- Tax Research
- Tax Preparation
- Financial Services
website: https://www.taxgpt.com
---
