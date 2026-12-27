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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/apnimed/security/apnimed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apnimed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apnimed.com/
- group: company
  title: ''
  type: About
  url: https://apnimed.com/about/
- group: company
  title: ''
  type: Blog
  url: https://apnimed.com/news/
- group: operate
  title: ''
  type: Support
  url: https://apnimed.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apnimed.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apnimed.com/privacy-policy/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.apnimed.com/
- group: company
  title: ''
  type: Careers
  url: https://apnimed.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apnimed
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/apnimed_stock/
- group: company
  title: ''
  type: BlogFeeds
  url: https://apnimed.com/feed/
- group: operate
  title: ''
  type: PressReleases
  url: https://apnimed.com/news/
- group: other
  title: ''
  type: Research
  url: https://apnimed.com/publications/
- group: agent
  href: https://artifacts.apis.io/apnimed/llms/apnimed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apnimed-llms.txt
- group: commercial
  href: https://artifacts.apis.io/apnimed/terms/apnimed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apnimed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apnimed/privacy/apnimed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apnimed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apnimed/eligibility/apnimed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apnimed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apnimed/ai-preferences/apnimed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apnimed-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apnimed/data-license/apnimed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apnimed-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Apnimed is a clinical-stage drug developer whose product is an oral pill (AD109) for obstructive sleep apnea, so there is no software surface to expose; apnimed.com is a WordPress marketing site whose full Yoast sitemap lists 24 pages and not one developer, API, or documentation page, and api./docs./developer.apnimed.com do not resolve in DNS.
  evidence:
  - status: 404
    url: https://apnimed.com/openapi.json
  - status: 404
    url: https://apnimed.com/llms.txt
  - status: 404
    url: https://apnimed.com/.well-known/agent-card.json
  - status: 404
    url: https://apnimed.com/.well-known/security.txt
  - status: 0
    url: https://api.apnimed.com/openapi.json
  - status: 404
    url: https://ir.apnimed.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Apnimed is a late-stage clinical-stage pharmaceutical company headquartered in Cambridge, Massachusetts, developing novel oral drug therapies for sleep-related breathing disorders. Its lead candidate AD109 (Oxnimbi) is a fixed-dose combination of an anti-muscarinic and a selective norepinephrine reuptake inhibitor, designed to improve upper-airway muscle activity and treat an underlying neuromuscular cause of obstructive sleep apnea (OSA) rather than manage it mechanically. The company was founded in 2017, partners with Shionogi through the Shionogi-Apnimed Sleep Science (SASS) joint venture, and had a New Drug Application for AD109 accepted by the FDA in 2026. Apnimed is a drug developer, not a software vendor: it publishes no developer portal, API documentation, or machine-readable API artifacts.'
image: https://apnimed.com/wp-content/themes/apnimed/favicon/android-icon-192x192.png
layout: provider
modified: '2026-08-06'
name: Apnimed
nav: Providers
network: true
overview: 'Apnimed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Healthcare, and Life Sciences.


  Apnimed''s developer surface includes engineering blog, support, and 18 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apnimed/apnimed-2026-08-07T161455.png
security:
- kind: domain-security
  name: Apnimed Domain Security
  slug: apnimed-domain-security
  summary_line: TLSv1.3 · DMARC
slug: apnimed
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Healthcare
- Life Sciences
- Sleep Medicine
- Clinical Trials
website: https://apnimed.com/
---
