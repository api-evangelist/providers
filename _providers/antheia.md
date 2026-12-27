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
  href: https://artifacts.apis.io/antheia/security/antheia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antheia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/antheia/llms/antheia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/antheia-llms.txt
- group: company
  title: ''
  type: Website
  url: https://antheia.bio/
- group: company
  title: ''
  type: About
  url: https://antheia.bio/about/
- group: company
  title: ''
  type: Blog
  url: https://antheia.bio/newsroom/blog-posts/
- group: company
  title: ''
  type: BlogRSS
  url: https://antheia.bio/newsroom/blog-posts/feed/
- group: operate
  title: ''
  type: PressReleases
  url: https://antheia.bio/newsroom/press-releases/
- group: company
  title: ''
  type: Newsletter
  url: https://antheia.bio/newsroom/newsletters/
- group: operate
  title: ''
  type: Support
  url: https://antheia.bio/contact/
- group: other
  title: ''
  type: KnowledgeBase
  url: https://antheia.bio/knowledge-base/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antheia.bio/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://antheia.bio/legal/
- group: company
  title: ''
  type: Careers
  url: https://antheia.bio/careers/
- group: other
  title: ''
  type: MediaKit
  url: https://antheia.bio/media-kit/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/antheiabio
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/antheiabio
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/antheia_stock/
- group: commercial
  href: https://artifacts.apis.io/antheia/terms/antheia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/antheia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/antheia/privacy/antheia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/antheia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/antheia/eligibility/antheia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/antheia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/antheia/data-license/antheia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/antheia-data-license.yml
created: '2026-08-02'
description: 'Antheia, Inc. is a Menlo Park, California synthetic-biology company that manufactures biosynthetic key starting materials (KSMs) and active pharmaceutical ingredients (APIs) for essential medicines. Founded on Christina Smolke''s Stanford research, Antheia engineers yeast strains that reconstruct long, complex plant biosynthetic pathways and ferment sugar into molecules previously obtainable only through agricultural cultivation, compressing production timelines from years to weeks. Commercial products include fermentation-derived thebaine, oripavine and scopolamine, with a development pipeline of 70+ KSMs and APIs spanning neurology, gastrointestinal and oncology programs. NOTE FOR THE CATALOG: Antheia''s "APIs" are Active Pharmaceutical Ingredients, not web APIs — the company publishes no developer API, SDK, or machine-readable interface contract.'
image: https://antheia.bio/wp-content/uploads/2023/03/Antheia_logo-submark_forestgreen.svg
layout: provider
modified: '2026-08-02'
name: Antheia
nav: Providers
network: true
overview: 'Antheia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Synthetic Biology, and Pharmaceuticals.


  Antheia''s developer surface includes engineering blog, support, and 19 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.43
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.4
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
screenshot: https://apis.io/screenshots/antheia/antheia-2026-08-07T161426.png
security:
- kind: domain-security
  name: Antheia Domain Security
  slug: antheia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: antheia
tags:
- Company
- Life Sciences
- Biotechnology
- Synthetic Biology
- Pharmaceuticals
- Manufacturing
- Supply Chain
- Fermentation
- Active Pharmaceutical Ingredients
- Drug Shortages
website: https://antheia.bio/
---
