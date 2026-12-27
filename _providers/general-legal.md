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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/general-legal/plans/general-legal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/general-legal-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/general-legal/security/general-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-legal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://general.legal
- group: company
  title: ''
  type: About
  url: https://general.legal/company/about
- group: commercial
  title: ''
  type: Pricing
  url: https://general.legal/company/pricing
- group: company
  title: ''
  type: Blog
  url: https://general.legal/resources/blog
- group: company
  title: ''
  type: Newsroom
  url: https://general.legal/newsroom
- group: operate
  title: ''
  type: Support
  url: https://general.legal/company/contact
- group: company
  title: ''
  type: Careers
  url: https://general.legal/company/careers
- group: start
  title: ''
  type: SignUp
  url: https://portal.general.legal/signup
- group: start
  title: ''
  type: Login
  url: https://portal.general.legal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://general.legal/misc/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://general.legal/misc/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/general-legal
- group: agent
  href: https://artifacts.apis.io/general-legal/llms/general-legal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/general-legal-llms.txt
- group: commercial
  href: https://artifacts.apis.io/general-legal/terms/general-legal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/general-legal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/general-legal/privacy/general-legal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/general-legal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/general-legal/eligibility/general-legal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/general-legal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/general-legal/ai-preferences/general-legal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/general-legal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/general-legal/data-license/general-legal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/general-legal-data-license.yml
created: '2026-07-17'
description: General Legal is an AI-native law firm for high-growth startups and SMBs, offering flat-fee commercial, corporate, and employment legal work delivered by U.S.-barred attorneys augmented with proprietary AI workflows. The firm focuses on contract review, redlining, negotiation, and drafting with transparent flat pricing (from $250) and fast turnaround (median under three hours), positioning itself as "outside counsel that scales like software." Practice areas include technology transactions, employment, data privacy, financial regulatory, blockchain/cryptocurrency, and emerging companies / VC. Founded in 2026 by Ryan Walker (ex-Casetext CTO), J.P. Mohler, and Javed Qadruddin, the company is a Y Combinator (W26) portfolio company that raised $11.5M across pre-seed and seed rounds. This profile was surfaced as a Y Combinator portfolio lead and enriched from public sources; General Legal is a legal-services company and does not currently publish a developer API.
image: https://cdn.prod.website-files.com/69d3ac38e8e442c9fce520b4/6a073ecb708e3d8ffc639f4b_49a76c6986df74c51aa83f6f5a579b30_og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.general.legal over HTTP; 6 tools listed.
  name: General Legal MCP Server
  slug: general-legal
modified: '2026-07-19'
name: General Legal
nav: Providers
network: true
overview: 'General Legal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Law Firms, Legal Tech, and Contracts.


  General Legal''s developer surface includes pricing, engineering blog, support, signup flow, and 16 more developer resources.'
plans:
- name: General Legal Plans Pricing
  plan_count: 13
  slug: general-legal-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.99
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 20.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/general-legal/general-legal-2026-07-25T215543.png
security:
- kind: domain-security
  name: General Legal Domain Security
  slug: general-legal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: general-legal
tags:
- Company
- Legal
- Law Firms
- Legal Tech
- Contracts
- Contract Review
- Compliance
- Artificial Intelligence
- Startups
- Y Combinator
website: https://general.legal
---
