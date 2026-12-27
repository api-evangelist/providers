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
- group: company
  title: ''
  type: Website
  url: https://metagenomi.co/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.metagenomi.co/
- group: company
  title: ''
  type: Blog
  url: https://metagenomi.co/news
- group: company
  title: ''
  type: Careers
  url: https://metagenomi.co/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Metagenomi
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metagenomi.co/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metagenomi.co/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/metagenomi_stock/
- group: build
  href: https://artifacts.apis.io/metagenomi/packages/metagenomi-packages.yml
  title: ''
  type: Packages
  url: packages/metagenomi-packages.yml
- group: auth
  href: https://artifacts.apis.io/metagenomi/security/metagenomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metagenomi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/metagenomi/llms/metagenomi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metagenomi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/metagenomi/terms/metagenomi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metagenomi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metagenomi/privacy/metagenomi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metagenomi-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/metagenomi/data-license/metagenomi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/metagenomi-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: 'Metagenomi (Nasdaq: MGX) is a clinical-stage in vivo genome-editing biotech whose product is a drug pipeline, not software — metagenomi.co is a seven-page Craft CMS marketing site whose own sitemap enumerates the entire property (about-us, research, novel-proprietary-systems, pipeline, terms-of-use, privacy-policy, careers) with no developer page of any kind, every spec and /.well-known/ path returns a real 404, and api./dev./developer./docs./app./platform.metagenomi.co do not resolve at all; the company''s first-party GitHub organization is genuine but holds zero public repositories, and its only published package — `metagenomi` on PyPI, internal Docker helper scripts rather than an API client — last shipped a release on 2019-07-31.'
  evidence:
  - status: 200
    url: https://metagenomi.co/
  - status: 404
    url: https://metagenomi.co/openapi.json
  - status: 404
    url: https://metagenomi.co/graphql
  - status: 404
    url: https://metagenomi.co/llms.txt
  - status: 404
    url: https://metagenomi.co/.well-known/agent-card.json
  - status: 404
    url: https://metagenomi.co/.well-known/security.txt
  - status: 200
    url: https://metagenomi.co/sitemaps-1-section-pages-1-sitemap.xml
  - status: 404
    url: https://ir.metagenomi.co/llms.txt
  - status: 200
    url: https://api.github.com/users/Metagenomi/repos
  - status: 200
    url: https://pypi.org/pypi/metagenomi/json
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: 'Metagenomi Therapeutics, Inc. (Nasdaq: MGX) is an Emeryville, California clinical-stage genetic medicines company that mines metagenomics — DNA sequenced directly from environmental microbial communities — together with machine learning to discover novel gene-editing machinery from otherwise unknown organisms, then engineers it into in vivo genome-editing therapies. Its published toolbox spans five system classes: programmable CRISPR nucleases, ultra-small nucleases that package into a single AAV vector, base editors the company describes as "the smallest CRISPR base editors known", RNA Mediated Integration Systems (RIGS) for template-encoded edits, and CRISPR Associated Transposases (CASTs) for gene integrations exceeding 10,000 base pairs. The company completed its initial public offering on the Nasdaq Global Select Market in February 2024 at $15.00 per share and partners with Ionis Pharmaceuticals on gene-editing programs including ApoC-III, transthyretin (TTR) and angiotensinogen
  (AGT). Metagenomi sells therapeutics, not software: metagenomi.co is a seven-page Craft CMS marketing site with no developer program, no API, no SDK and no machine-readable specification of any kind. Its GitHub organization is real and first-party but publishes zero public repositories, and its only first-party software package — the `metagenomi` PyPI library of internal Docker helper scripts — has not shipped a release since July 2019.'
image: https://metagenomi.imgix.net/metagenomi-seo-image.png?auto=compress%2Cformat&crop=focalpoint&fit=crop&fp-x=0.5&fp-y=0.5&h=630&q=60&w=1200&s=dcdcd18b56fbe733f9ccf2ad0dd474dd
layout: provider
modified: '2026-08-25'
name: Metagenomi
nav: Providers
network: true
overview: 'Metagenomi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Gene Editing, and CRISPR.


  Metagenomi''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.9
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
screenshot: https://apis.io/screenshots/metagenomi/metagenomi-2026-10-11T111034.png
security:
- kind: domain-security
  name: Metagenomi Domain Security
  slug: metagenomi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metagenomi
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Gene Editing
- CRISPR
- Genetic Medicine
- Genomics
- Drug Discovery
- Life Sciences
- Machine Learning
- Metagenomics
- Research
website: https://metagenomi.co/
---
