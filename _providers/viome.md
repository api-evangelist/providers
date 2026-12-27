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
  href: https://artifacts.apis.io/viome/security/viome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.viome.com/
- group: company
  title: ''
  type: Blog
  url: https://www.viome.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.viome.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Viome
- group: commercial
  title: ''
  type: Pricing
  url: https://www.viome.com/products
- group: start
  title: ''
  type: Login
  url: https://my.viome.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viome.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viome.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/viome/llms/viome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viome-llms.txt
- group: build
  href: https://artifacts.apis.io/viome/packages/viome-packages.yml
  title: ''
  type: Packages
  url: packages/viome-packages.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/viome_stock/
- group: commercial
  href: https://artifacts.apis.io/viome/terms/viome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viome/privacy/viome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/viome/eligibility/viome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viome-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/viome/data-license/viome-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viome-data-license.yml
created: '2026-08-02'
description: Viome (Viome Life Sciences) is a health technology company founded in 2016 by Naveen Jain that uses metatranscriptomic RNA sequencing — a technique originally developed for biodefense at Los Alamos National Laboratory — combined with artificial intelligence to measure active gene expression across the gut microbiome, oral microbiome, and human cells. From at-home stool, saliva, and finger-prick blood samples the company produces over 50 health scores across eight categories (BioAge, Gut Health, Oral Health, Energy, Inflammaging, Mood/Memory/Focus, Immunity, and Heart and Metabolic Health), personalized food recommendations across more than 370 foods, and custom-blended precision supplements and biotics. Products include the Full Body Intelligence, Gut Intelligence, and Oral Health Intelligence tests plus the CancerDetect saliva screening test for oral and throat cancer. Viome operates in over 100 countries, publishes peer-reviewed research in NPJ Genomic Medicine, iScience,
  and Microbiome, and runs a Life Sciences research division. Viome publishes no public developer API or machine-readable API contract; its consumer app at my.viome.com is served by an undocumented private backend, and the only agent-facing artifact the company publishes is a curated llms.txt.
image: https://strapi.azure.viome.com/viome-strapi/uploads/1024x1024bb_16f1932f97.png
layout: provider
modified: '2026-08-02'
name: Viome
nav: Providers
network: true
overview: 'Viome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Microbiome, and Genomics.


  Viome''s developer surface includes engineering blog, support, pricing, and 13 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.62
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viome/viome-2026-09-02T165943.png
security:
- kind: domain-security
  name: Viome Domain Security
  slug: viome-domain-security
  summary_line: TLSv1.3 · DMARC
slug: viome
tags:
- Company
- Health
- Healthcare
- Microbiome
- Genomics
- Diagnostics
- Nutrition
- Life Sciences
- Artificial Intelligence
- Consumer Health
website: https://www.viome.com/
---
