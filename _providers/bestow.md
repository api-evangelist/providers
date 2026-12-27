---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bestow/security/bestow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bestow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bestow.com
- group: other
  title: ''
  type: ApplicationSuite
  url: https://www.bestow.com/application-suite
- group: other
  title: ''
  type: Underwriting
  url: https://www.bestow.com/underwriting
- group: build
  title: ''
  type: AgentTools
  url: https://www.bestow.com/agent-tools
- group: build
  title: ''
  type: Integrations
  url: https://www.bestow.com/integrations
- group: company
  title: ''
  type: APIPartners
  url: https://www.bestow.com/api-partners
- group: docs
  title: ''
  type: PartnerDocs
  url: https://docs.bestow.com
- group: company
  title: ''
  type: PartnerAPI
  url: https://api.hellobestow.com
- group: operate
  title: ''
  type: FAQ
  url: https://www.bestow.com/faq
- group: other
  title: ''
  type: Insights
  url: https://www.bestow.com/insights
- group: company
  title: ''
  type: Newsroom
  url: https://www.bestow.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.bestow.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.bestow.com/contact
- group: commercial
  title: ''
  type: License
  url: https://www.bestow.com/licenses
- group: commercial
  title: ''
  type: Terms
  url: https://www.bestow.com/terms-conditions
- group: commercial
  title: ''
  type: Privacy
  url: https://www.bestow.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bestowtech/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@bestow_tech
- group: other
  title: ''
  type: Medium
  url: https://medium.com/bestowinc
- group: commercial
  href: https://artifacts.apis.io/bestow/terms/bestow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bestow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bestow/privacy/bestow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bestow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bestow/eligibility/bestow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bestow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bestow/data-license/bestow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bestow-data-license.yml
created: '2026-05-25'
description: Bestow is a Dallas, Texas life insurance technology company building a unified SaaS platform for life insurance carriers, agents, and embedded partners. Founded in 2016, Bestow provides end-to-end and modular solutions across new business and policy administration, including a digital Application Suite for quote, illustration, and application journeys; an Underwriting engine and workbench with instant, fully automated decisioning powered by machine learning on actuarial data; an Agent Portal and sales management tooling; an Admin Portal and Customer Portal for self-service; TPA (Third-Party Administrator) services; a Performance IQ analytics surface; and a Data Optimization Suite for modeling, integrations, and activation. Bestow's Protect API and associated SDK power embedded life insurance — letting fintechs, banks, financial institutions, P&C carriers, mortgage platforms, and benefits providers offer instant term life, final expense, and IUL coverage inside their own apps
  and websites, with Bestow handling underwriting, payment, billing, policy delivery, and ongoing administration behind the scenes. Integrations span ACORD life and annuities data standards, Adyen for payments, Cloudflare for identity and security, and data vendors including Bevel, Clareto, EIS, ExamOne, and Human API ReFlex Select. There is no publicly accessible developer portal or API reference — partner documentation, sandbox access, and Protect API onboarding are gated behind a partner login at docs.bestow.com and arranged through Bestow's sales and partnerships team.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bestow.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.bestow.com over HTTP.
  name: Bestow MCP Server
  slug: bestow
modified: '2026-05-25'
name: Bestow
nav: Providers
network: true
overview: 'Bestow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Life Insurance, Insurtech, Embedded Insurance, and Insurance As A Service.


  Bestow''s developer surface includes FAQ, terms of service, privacy policy, YouTube channel, and 20 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.4
      facet: regulatory
      mean: 16.6
      score: 7.3
      weight: 0.15
    base: 9.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.3
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bestow/bestow-2026-06-20T173210.png
security:
- kind: domain-security
  name: Bestow Domain Security
  slug: bestow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bestow
tags:
- Insurance
- Life Insurance
- Insurtech
- Embedded Insurance
- Insurance As A Service
- Underwriting
- Policy Administration
- Term Life
- Final Expense
- IUL
- Protect API
- SDK
- ACORD
- Financial Services
website: https://www.bestow.com
---
