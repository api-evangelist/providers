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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.concentrix.com/
- group: company
  title: ''
  type: About
  url: https://www.concentrix.com/about/
- group: company
  title: ''
  type: Newsroom
  url: https://www.concentrix.com/news/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.prnewswire.com/news-releases/synnex-corporation-announces-acquisition-of-convergys-to-close-on-october-5-2018-300724049.html
- group: company
  title: ''
  type: Careers
  url: https://jobs.concentrix.com/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.concentrix.com/contact/
- group: company
  title: ''
  type: Partners
  url: https://www.concentrix.com/partners/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.concentrix.com/wp-content/uploads/2024/04/Concentrix-Website-Terms-of-Use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.concentrix.com/legal/privacy-notice/
- group: company
  title: ''
  type: Blog
  url: https://www.concentrix.com/feed/
- group: agent
  href: https://artifacts.apis.io/convergys/llms/convergys-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convergys-llms.txt
- group: auth
  href: https://artifacts.apis.io/convergys/security/convergys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convergys-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/convergys/terms/convergys-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convergys-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convergys/eligibility/convergys-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convergys-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/convergys/ai-preferences/convergys-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/convergys-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/convergys/data-license/convergys-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convergys-data-license.yml
coverage:
  checked: '2026-09-07'
  detail: Convergys was merged into Concentrix in October 2018 and its own web estate has since been switched off — www.convergys.com is an Azure App Service redirect app that now answers "403 Site Disabled" on every path (including a control path that cannot exist) behind an expired TLS certificate, and developer.convergys.com still resolves to a Concentrix CVG Brite Voice Systems address block with TCP 80 and 443 both closed, so there is no surviving Convergys host left to read a contract from.
  evidence:
  - status: 403
    url: http://www.convergys.com/
  - status: 403
    url: http://www.convergys.com/.well-known/security.txt
  - status: 404
    url: https://www.concentrix.com/.well-known/api-catalog
  reason: defunct
  state: none
created: '2026-03-23'
description: 'Convergys Corporation was a global leader in customer management services — contact center outsourcing, workforce management, customer analytics and digital customer experience platforms — serving communications, financial services, healthcare, retail and technology clients. SYNNEX acquired Convergys in October 2018 and merged it into Concentrix; the brand was retired and its offerings were folded into the Concentrix portfolio. Convergys published no public API or developer program that survives. Probed 2026-09-07: www.convergys.com is an Azure App Service redirect app that has been switched off and now answers "403 Site Disabled" on every path with an expired TLS certificate, and developer.convergys.com still resolves to an address block registered to Concentrix CVG Brite Voice Systems LLC with both HTTP ports closed. The successor company, Concentrix, is profiled separately and delivers most platform integration through enterprise contracts rather than a public developer
  program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/convergys.png
layout: provider
modified: '2026-09-07'
name: Convergys
nav: Providers
network: true
overview: 'Convergys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Acquired, Analytics, Business Process Outsourcing, Concentrix, and Contact Center.


  Convergys'' developer surface includes engineering blog and 15 more developer resources.'
press:
- date: ''
  title: NEC to acquire Convergys data management business for US ...
  url: https://www.computerworld.com/article/1445866/nec-to-acquire-convergys-data-management-business-for-us-449-million.html
- date: ''
  title: Convergys Analytics
  url: https://www.cxnetwork.com/cx-experience/articles/convergys-analytics
- date: ''
  title: Concentrix gets up close and personal with ...
  url: https://www.horsesforsources.com/convergys-concentrix_062918/
- date: ''
  title: SYNNEX Corporation Announces Acquisition of Convergys ...
  url: https://www.prnewswire.com/news-releases/synnex-corporation-announces-acquisition-of-convergys-to-close-on-october-5-2018-300724049.html
- date: ''
  title: 'It''s here. #Concentrix completes the acquisition of # ...'
  url: https://www.facebook.com/convergysglobal/posts/its-here-concentrix-completes-the-acquisition-of-convergys-creating-the-worlds-g/10156626173185786/
random_paper: 32
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/convergys/convergys-2026-06-20T174957.png
security:
- kind: domain-security
  name: Convergys Domain Security
  slug: convergys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: convergys
tags:
- Acquired
- Analytics
- Business Process Outsourcing
- Concentrix
- Contact Center
- Customer Experience
- Customer Management
- Workforce Management
website: https://www.concentrix.com/
---
