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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/mosaic/security/mosaic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mosaic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mosaic.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mosaictech
- group: agent
  title: ''
  type: LlmsText
  url: https://www.mosaic.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/mosaic/llms/mosaic-llms.txt
  title: llms.txt (harvested verbatim)
  type: LLMsTxt
  url: llms/mosaic-llms.txt
- group: company
  title: ''
  type: About
  url: https://www.mosaic.com/en/who-we-are/
- group: other
  title: ''
  type: Services
  url: https://www.mosaic.com/en/what-we-do/
- group: other
  title: ''
  type: Portfolio
  url: https://www.mosaic.com/en/our-work/
- group: company
  title: News + insights
  type: Blog
  url: https://www.mosaic.com/en/news/
- group: company
  title: ''
  type: Careers
  url: https://www.mosaic.com/en/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.mosaic.com/en/contact/
- group: commercial
  title: Acosta Group terms and conditions of use (linked from the mosaic.com footer)
  type: TermsOfService
  url: https://www.acosta.group/terms-and-conditions-of-use/
- group: commercial
  title: Acosta Group privacy policy (linked from the mosaic.com footer)
  type: PrivacyPolicy
  url: https://www.acosta.group/privacy-policy/
- group: other
  title: ''
  type: Accessibility
  url: https://www.acosta.group/integrated-accessibility-standards-policy/
- group: auth
  title: Acosta Group security compliance + vulnerability disclosure policy (parent company)
  type: Security
  url: https://www.acosta.group/security/
- group: auth
  title: Acosta Group SOC 2 Type II (parent company)
  type: Compliance
  url: https://www.acosta.group/security/
- group: auth
  href: https://artifacts.apis.io/mosaic/security/mosaic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mosaic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mosaic/security/mosaic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mosaic-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/mosaic/plans/mosaic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mosaic-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/mosaic/terms/mosaic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mosaic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mosaic/eligibility/mosaic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mosaic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mosaic/ai-preferences/mosaic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mosaic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mosaic/data-license/mosaic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mosaic-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: 'Mosaic sells experiential marketing, corporate events, shopper programs and outsourced retail field labor — software is not the product, so there is nothing to expose: every OpenAPI/GraphQL/MCP/.well-known probe on www.mosaic.com returns the site''s Next.js 404, developer.mosaic.com and api.mosaic.com do not resolve, and the company''s own llms.txt indexes only company, service-line, case-study, office and policy pages.'
  evidence:
  - status: 200
    url: https://www.mosaic.com/llms.txt
  - status: 404
    url: https://www.mosaic.com/openapi.json
  - status: 404
    url: https://www.mosaic.com/.well-known/agent-card.json
  - status: 200
    url: https://www.mosaic.com/sitemap-0.xml
  - status: 0
    url: https://developer.mosaic.com
  reason: not-a-software-company
  state: none
created: '2026-03-21'
description: Mosaic is a North American brand experience agency with global reach, and one of the pillar agencies of Acosta Group. It works across four service lines — experiential marketing, B2B corporate experiences and events, integrated commerce and shopper programs, and field sales and marketing — plus third-party labor, assisted selling, retail merchandising, sales training, retail execution and surge staffing for retail, B2B and CPG environments. With roots in Toronto and Dallas and offices in Jacksonville, Mosaic says it has spent more than 35 years building brand experiences designed to drive awareness, engagement, conversion and behaviour change. Mosaic publishes no developer program, API documentation or machine-readable API contract.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mosaic.png
layout: provider
modified: '2026-08-13'
name: Mosaic
nav: Providers
network: true
overview: 'Mosaic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Brand Experience, Agency, Fortune 500, and Experiential Marketing.


  Mosaic''s developer surface includes engineering blog and 22 more developer resources.'
plans:
- name: Mosaic Plans Pricing
  plan_count: 0
  slug: mosaic-plans-pricing
press:
- date: ''
  title: Mosaic Insurance and DXC Technology launch innovative ...
  url: https://www.mosaicinsurance.com/resources/press-releases/~/mosaic-insurance-and-dxc-technology-launch-innovative-technology-platform-for-specialty-insurance/
- date: ''
  title: Adtran launches Mosaic One Clarity to transform network ...
  url: https://www.adtran.com/en/newsroom/press-releases/20251014-adtran-launches-mosaic-one-clarity-to-transform-network-operations
- date: ''
  title: Databricks Unveils New Mosaic AI Capabilities to Help ...
  url: https://www.databricks.com/company/newsroom/press-releases/databricks-unveils-new-mosaic-ai-capabilities-help-customers-build
- date: ''
  title: Mosaic Raises $18M Series A To Build AI-Driven ...
  url: https://www.prnewswire.com/news-releases/mosaic-raises-18m-series-a-to-build-ai-driven-operating-system-for-deal-makers-302749548.html
- date: ''
  title: MOSAIC Coalition Launches to Operationalize AI Security ...
  url: https://www.cisecurity.org/about-us/media/press-release/mosaic-coalition-launches-to-operationalize-ai-security-standards-and-reduce-industry-fragmentation
random_paper: 36
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 15.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.19
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mosaic/mosaic-2026-06-20T185813.png
security:
- kind: domain-security
  name: Mosaic Domain Security
  slug: mosaic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mosaic Vulnerability Disclosure
  slug: mosaic-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Mosaic Trust Center
  slug: mosaic-trust-center
  summary_line: SOC 2 Type II
slug: mosaic
tags:
- Marketing
- Brand Experience
- Agency
- Fortune 500
- Experiential Marketing
- Field Marketing
- Retail Merchandising
- Integrated Commerce
- Event
website: https://www.mosaic.com
---
