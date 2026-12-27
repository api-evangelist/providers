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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/rezo-therapeutics/security/rezo-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezo-therapeutics-domain-security.yml
- group: other
  href: https://artifacts.apis.io/rezo-therapeutics/well-known/rezo-therapeutics-content-signals.yml
  title: ''
  type: ContentSignal
  url: well-known/rezo-therapeutics-content-signals.yml
- group: company
  title: ''
  type: Website
  url: https://rezotx.com/
- group: company
  title: ''
  type: Blog
  url: https://rezotx.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rezotx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rezotx.com/terms-of-use/
- group: company
  title: ''
  type: About
  url: https://rezotx.com/technology/
- group: company
  title: ''
  type: Careers
  url: https://rezotx.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rezotx
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/rezo-therapeutics
- group: commercial
  href: https://artifacts.apis.io/rezo-therapeutics/terms/rezo-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rezo-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rezo-therapeutics/privacy/rezo-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rezo-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rezo-therapeutics/eligibility/rezo-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rezo-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rezo-therapeutics/ai-preferences/rezo-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rezo-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rezo-therapeutics/data-license/rezo-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rezo-therapeutics-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Rezo Therapeutics is a clinical-stage biopharmaceutical company whose entire public web presence is nine WordPress pages (home, technology, team, careers, news, investors, privacy, terms, one stub) with no developer, docs, or API section anywhere in its sitemap; the only machine-readable surface on rezotx.com is the generic WordPress core and Jetpack /wp-json route index that every WordPress.com-hosted site serves, which is site infrastructure and not a product API.
  evidence:
  - status: 200
    url: https://rezotx.com/wp-sitemap-posts-page-1.xml
  - status: 404
    url: https://rezotx.com/openapi.json
  - status: 404
    url: https://rezotx.com/graphql
  - status: 404
    url: https://rezotx.com/llms.txt
  - status: 404
    url: https://rezotx.com/.well-known/agent-card.json
  - status: 404
    url: https://rezotx.com/.well-known/agent.json
  - status: 404
    url: https://rezotx.com/.well-known/security.txt
  - status: 404
    url: https://rezotx.com/.well-known/api-catalog
  - status: 200
    url: https://rezotx.com/robots.txt
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Rezo Therapeutics is a San Francisco (Mission Bay) biopharmaceutical company spun out of the Quantitative Biosciences Institute (QBI) at UCSF, co-founded by Nevan Krogan, that is building a disease-agnostic network-biology drug discovery platform. Its "sequence to systems to drugs" approach integrates proteomics, human genetics, structural biology, medicinal chemistry, bioinformatics and machine learning to construct comprehensive maps of molecular disease networks and identify novel, druggable targets for precision therapeutics, with an initial focus on oncology. The company launched in November 2022 with a $78M Series A led by SR One, a16z Bio + Health and Norwest Venture Partners, and appointed Derek Hicks as chief executive officer in August 2025. Rezo is a therapeutics developer rather than a software vendor: its computational platform is internal R&D tooling, and the company publishes no public API, SDK, developer portal or machine-readable contract of any kind.'
image: https://i0.wp.com/rezotx.com/wp-content/uploads/2026/03/cropped-Rezo-Icon-Favicon-1.png?fit=512%2C512&ssl=1
layout: provider
modified: '2026-08-26'
name: Rezo Therapeutics
nav: Providers
network: true
overview: 'Rezo Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Discovery, and Oncology.


  Rezo Therapeutics'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rezo-therapeutics/rezo-therapeutics-2026-09-02T153743.png
security:
- kind: domain-security
  name: Rezo Therapeutics Domain Security
  slug: rezo-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rezo-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Oncology
- Proteomics
- Life Sciences
- Precision Medicine
- Artificial Intelligence
- Health
website: https://rezotx.com/
---
