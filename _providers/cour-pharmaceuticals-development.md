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
  href: https://artifacts.apis.io/cour-pharmaceuticals-development/security/cour-pharmaceuticals-development-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cour-pharmaceuticals-development-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://courpharma.com/
- group: company
  title: ''
  type: About
  url: https://courpharma.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://courpharma.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://courpharma.com/feed/
- group: company
  title: ''
  type: Partners
  url: https://courpharma.com/partnerships/
- group: company
  title: ''
  type: Careers
  url: https://courpharma.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://courpharma.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://courpharma.com/terms-of-use/
- group: other
  title: ''
  type: Accessibility
  url: https://courpharma.com/accessibility/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/cour-pharmaceuticals-development_stock/
- group: commercial
  href: https://artifacts.apis.io/cour-pharmaceuticals-development/terms/cour-pharmaceuticals-development-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cour-pharmaceuticals-development-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cour-pharmaceuticals-development/privacy/cour-pharmaceuticals-development-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cour-pharmaceuticals-development-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cour-pharmaceuticals-development/eligibility/cour-pharmaceuticals-development-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cour-pharmaceuticals-development-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cour-pharmaceuticals-development/data-license/cour-pharmaceuticals-development-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cour-pharmaceuticals-development-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: COUR Pharma is a clinical-stage biotech developing CNP nanoparticle immune-tolerance therapies; its entire public site is a WordPress marketing/investor site with no developer section, api./developer./docs.courpharma.com do not resolve in DNS, and every contract and /.well-known/ probe returned the site's HTML 404 — the only machine-readable endpoint on the host is stock WordPress /wp-json/ CMS plumbing (Elementor, Astra, Forminator), not a product API.
  evidence:
  - status: 404
    url: https://courpharma.com/openapi.json
  - status: 404
    url: https://courpharma.com/.well-known/agent-card.json
  - status: 404
    url: https://courpharma.com/.well-known/security.txt
  - status: 404
    url: https://courpharma.com/llms.txt
  - status: 404
    url: https://courpharma.com/graphql
  - status: 0
    url: https://api.courpharma.com/
  reason: not-a-software-company
  state: none
created: '2026-08-11'
description: 'COUR Pharmaceuticals Development Co., Inc. (COUR Pharma) is a privately held, clinical-stage biotechnology company founded in 2012 and headquartered in the Chicago area (Northbrook/Skokie, Illinois), spun out of research at Northwestern University. COUR develops antigen-specific immune tolerance therapies built on its proprietary COUR Nanoparticle (CNP) platform: biodegradable polymer nanoparticles of roughly 500 nm carrying about 1% disease-specific antigen, which mimic apoptotic bodies so that antigen-presenting cells in the liver and spleen re-recognize the antigen as self, deleting pathogenic T cells and expanding regulatory T cells. Active clinical programs include CNP-103 for Type 1 Diabetes and CNP-106 for Myasthenia Gravis, with earlier work in Primary Biliary Cholangitis and Celiac Disease. COUR is a therapeutics developer, not a software or platform company: it publishes no developer program, no public API, and no machine-readable API contract of any kind.'
image: https://courpharma.com/wp-content/uploads/2025/06/Cour-OG.png
layout: provider
modified: '2026-08-11'
name: Cour Pharmaceuticals Development
nav: Providers
network: true
overview: 'Cour Pharmaceuticals Development is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Immunology.


  Cour Pharmaceuticals Development''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.46
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cour-pharmaceuticals-development/cour-pharmaceuticals-development-2026-09-02T145152.png
security:
- kind: domain-security
  name: Cour Pharmaceuticals Development Domain Security
  slug: cour-pharmaceuticals-development-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cour-pharmaceuticals-development
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Immunology
- Autoimmune Disease
- Clinical Trials
- Nanotechnology
- Drug Development
- Healthcare
website: https://courpharma.com/
---
