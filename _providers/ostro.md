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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://ostro.veeva.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://ostro.veeva.com/feed/
- group: auth
  href: https://artifacts.apis.io/ostro/security/ostro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ostro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ostro.veeva.com/
- group: agent
  href: https://artifacts.apis.io/ostro/llms/ostro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ostro-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://ostro.veeva.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ostro.veeva.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ostro.veeva.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ostrohealth
- group: commercial
  href: https://artifacts.apis.io/ostro/plans/ostro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ostro-plans-pricing.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://www.veeva.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/veeva-ostro
- group: company
  title: ''
  type: Careers
  url: https://ostro.veeva.com/careers
- group: company
  title: ''
  type: About
  url: https://ostro.veeva.com/company
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/ostro_stock/
- group: commercial
  href: https://artifacts.apis.io/ostro/terms/ostro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ostro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ostro/privacy/ostro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ostro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ostro/eligibility/ostro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ostro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ostro/ai-preferences/ostro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ostro-ai-preferences.yml
coverage:
  checked: '2026-08-26'
  detail: Ostro sells a managed AI brand-engagement platform to pharma marketing teams and ships nothing to developers — ostro.veeva.com has no /developers, /docs, /pricing or API reference, no api./developer./docs. subdomain resolves on ostrohealth.com, and the ostrohealth GitHub org holds only a Webflow export and a job-descriptions repo.
  evidence:
  - status: 404
    url: https://ostro.veeva.com/openapi.json
  - status: 404
    url: https://ostro.veeva.com/.well-known/api-catalog
  - status: 404
    url: https://ostro.veeva.com/pricing
  - status: 0
    url: https://api.ostrohealth.com/
  - status: 200
    url: https://api.github.com/orgs/ostrohealth/repos
  - status: 200
    url: https://ostro.veeva.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Ostro (Veeva Ostro) is an AI-powered brand engagement platform for life sciences. Founded in 2019 as RxDefine and legally incorporated as Rise Healthcare Tech, Inc., the Miami-based, remote-first company turns a pharmaceutical brand''s existing PRC/MLR-approved content into compliant, two-way conversational AI across web, email and SMS. Its products are Navigate (web engagement), Airmark (conversational email for HCPs), Prompt (SMS) and Tailor (brand-website intelligence), unified in September 2025 into a single digital experience. The platform is grounded exclusively in approved content and is designed not to generate novel responses, which is how it clears promotional-review requirements. Veeva Systems (NYSE: VEEV) acquired Ostro on 2026-03-10 for approximately $100M and runs it as an independent unit whose capabilities are being folded into Veeva Commercial Cloud. Ostro publishes no public developer program, API reference or machine-readable contract; its only machine-readable
  surface is an llms.txt served at its own website root.'
image: https://cdn.prod.website-files.com/634f008d7831c61867845aad/69dd6a20fe40f5dff2a56a40_Veeva-Ostro-Open-Graph.png
layout: provider
modified: '2026-10-06'
name: Ostro
nav: Providers
network: true
overview: 'Ostro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Pharmaceuticals, Healthcare, and Artificial Intelligence.


  Ostro''s developer surface includes engineering blog and 18 more developer resources.'
plans:
- name: Ostro Plans Pricing
  plan_count: 0
  slug: ostro-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 12.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ostro/ostro-2026-09-02T150900.png
security:
- kind: domain-security
  name: Ostro Domain Security
  slug: ostro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ostro
tags:
- Company
- Life Sciences
- Pharmaceuticals
- Healthcare
- Artificial Intelligence
- Conversational AI
- Patient Engagement
- Marketing
- Software-as-a-Service
website: https://ostro.veeva.com/
---
