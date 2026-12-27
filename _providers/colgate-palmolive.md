---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- group: auth
  href: https://artifacts.apis.io/colgate-palmolive/security/colgate-palmolive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colgate-palmolive-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/colpal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/colgate-palmolive
- group: company
  title: ''
  type: Website
  url: https://www.colgatepalmolive.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.colgatepalmolive.com/
- group: other
  title: ''
  type: Sustainability
  url: https://www.colgatepalmolive.com/en-us/sustainability
- group: company
  title: ''
  type: Website
  url: https://www.hillspet.com/
- group: company
  title: ''
  type: Careers
  url: https://jobs.colgate.com/
- group: company
  title: ''
  type: Partners
  url: https://www.colgatepalmolive.com/en-us/suppliers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.colgatepalmolive.com/en-us/legal-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.colgatepalmolive.com/en-us/legal-privacy-policy/terms-of-use
- group: auth
  href: https://artifacts.apis.io/colgate-palmolive/security/colgate-palmolive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/colgate-palmolive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/colgate-palmolive/security/colgate-palmolive-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/colgate-palmolive-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/colgate-palmolive/conformance/colgate-palmolive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/colgate-palmolive-conformance.yml
- group: build
  href: https://artifacts.apis.io/colgate-palmolive/packages/colgate-palmolive-packages.yml
  title: ''
  type: Packages
  url: packages/colgate-palmolive-packages.yml
- group: agent
  href: https://artifacts.apis.io/colgate-palmolive/llms/colgate-palmolive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/colgate-palmolive-llms.txt
- group: commercial
  href: https://artifacts.apis.io/colgate-palmolive/plans/colgate-palmolive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/colgate-palmolive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/colgate-palmolive/rate-limits/colgate-palmolive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/colgate-palmolive-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.colgatepalmolive.com/en-us/news
- group: commercial
  href: https://artifacts.apis.io/colgate-palmolive/terms/colgate-palmolive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/colgate-palmolive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/colgate-palmolive/privacy/colgate-palmolive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/colgate-palmolive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/colgate-palmolive/eligibility/colgate-palmolive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/colgate-palmolive-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/colgate-palmolive/data-license/colgate-palmolive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/colgate-palmolive-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: 'Colgate-Palmolive ships consumer products, not software: developer.colgatepalmolive.com and api.colgatepalmolive.com do not resolve at all, and no OpenAPI, GraphQL, AsyncAPI, .proto or WSDL exists on any of its seven public hosts or in its own verified GitHub org (github.com/colpal, 38 public repos, all internal CI tooling). Its real machine-to-machine footprint is retail EDI and supplier onboarding routed to third-party platforms (Taulia, Tungsten), which belong to those vendors rather than to Colgate-Palmolive.'
  evidence:
  - status: 0
    url: https://developer.colgatepalmolive.com/
  - status: 0
    url: https://api.colgatepalmolive.com/
  - status: 403
    url: https://www.colgatepalmolive.com/openapi.json
  - status: 403
    url: https://www.colgatepalmolive.com/.well-known/api-catalog
  reason: no-developer-program
  state: none
created: '2025-03-21'
description: Colgate-Palmolive Company is a global consumer-products manufacturer operating in oral care, personal care, home care, and pet nutrition through brands such as Colgate, Palmolive, Hill's Pet Nutrition, Speed Stick, Ajax, and Softsoap. Colgate-Palmolive does not publish a general-purpose public developer REST API. Its B2B integration footprint is centered on EDI exchanges with retail trading partners (X12 messages, AS2, VAN), supplier integrations through SAP Ariba, and internal corporate systems. There is also a corporate sustainability and ESG reporting surface, but it is not exposed as a developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/colgate-palmolive.png
layout: provider
modified: '2026-09-05'
name: Colgate-Palmolive
nav: Providers
network: true
overview: 'Colgate-Palmolive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer Products, Consumer Packaged Goods, EDI, Oral Care, and Personal Care.


  Colgate-Palmolive''s developer surface includes engineering blog and 22 more developer resources.'
plans:
- name: Colgate-Palmolive Plans Pricing
  plan_count: 0
  slug: colgate-palmolive-plans-pricing
press:
- date: ''
  title: Leverages Artificial Intelligence
  url: https://www.colgatepalmolive.com/en-us/who-we-are/our-policies/artificial-intelligence-policy
- date: ''
  title: Colgate-Palmolive signs on to AI tool for biomaterials ...
  url: https://www.packagingdive.com/news/erthos-colgate-palmolive-zya-ai-platform-biomaterials-development/759412/
- date: ''
  title: How Colgate leverages AI and Big Data
  url: https://blackswan.com/resources/our-thinking/how-colgate-leverages-ai-and-big-data
- date: ''
  title: How Colgate-Palmolive's Hello amplifies marketing by gut- ...
  url: https://www.marketingdive.com/news/how-colgate-palmolives-hello-amplifies-marketing-by-gut-checking-ai/802878/
- date: ''
  title: Colgate - Harnessing AI for innovative oral care
  url: https://www.efp.org/publications-hub/colgate-harnessing-ai-for-innovative-oral-care-how-colgate-palmolive-is-taking-on-the-charge/
random_paper: 29
rate_limits:
- limit_count: 0
  name: Colgate-Palmolive Rate Limits
  slug: colgate-palmolive-rate-limits
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 15.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.83
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 16.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/colgate-palmolive/colgate-palmolive-2026-06-20T174744.png
security:
- kind: domain-security
  name: Colgate-Palmolive Domain Security
  slug: colgate-palmolive-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Colgate-Palmolive Vulnerability Disclosure
  slug: colgate-palmolive-vulnerability-disclosure
  summary_line: contact published
slug: colgate-palmolive
tags:
- Consumer Products
- Consumer Packaged Goods
- EDI
- Oral Care
- Personal Care
- Pet Nutrition
- Retail
- Fortune 500
- Household Products
website: https://www.colgatepalmolive.com/
---
