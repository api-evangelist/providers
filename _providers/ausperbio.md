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
  href: https://artifacts.apis.io/ausperbio/security/ausperbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ausperbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ausperbio.com/
- group: company
  title: ''
  type: About
  url: https://www.ausperbio.com/company.html
- group: other
  title: ''
  type: Team
  url: https://www.ausperbio.com/leadership.html
- group: other
  title: ''
  type: Product
  url: https://www.ausperbio.com/platform.html
- group: other
  title: ''
  type: Research
  url: https://www.ausperbio.com/pipeline.html
- group: company
  title: ''
  type: Blog
  url: https://www.ausperbio.com/news.html
- group: company
  title: ''
  type: News
  url: https://www.ausperbio.com/news.html
- group: operate
  title: ''
  type: Support
  url: https://www.ausperbio.com/contact-us.html
- group: operate
  title: ''
  type: Contact
  url: https://www.ausperbio.com/contact-us.html
- group: company
  title: ''
  type: Careers
  url: https://www.ausperbio.com/careers.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ausperbio.com/term.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ausperbio.com/privacy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ausperbio
- group: agent
  href: https://artifacts.apis.io/ausperbio/llms/ausperbio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ausperbio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ausperbio/terms/ausperbio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ausperbio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ausperbio/privacy/ausperbio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ausperbio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ausperbio/eligibility/ausperbio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ausperbio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ausperbio/data-license/ausperbio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ausperbio-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: AusperBio develops antisense-oligonucleotide and siRNA drugs for chronic hepatitis B, so there is no software product to expose; ausperbio.com is a Vue single-page app that returns an identical 2,601-byte shell (md5 519d85ce…) for every path including invented ones, and the only machine-readable API description on the estate is the springdoc description of the private Spring Boot CMS at cms.ausperbio.com/jzy-admin/, which is correctly 401-gated and is site infrastructure rather than a product surface.
  evidence:
  - note: Soft 404 — byte-identical to the SPA shell returned for a nonexistent control path.
    status: 200
    url: https://www.ausperbio.com/openapi.json
  - note: Control path proving every 200 on this host is the SPA catch-all.
    status: 200
    url: https://www.ausperbio.com/definitely-not-a-real-path-zzz999
  - note: Soft 404 — SPA shell, not an llms.txt.
    status: 200
    url: https://www.ausperbio.com/llms.txt
  - note: Soft 404 — SPA shell, not an agent card. No A2A card published.
    status: 200
    url: https://www.ausperbio.com/.well-known/agent-card.json
  - note: Returns {"code":401,"msg":""} — springdoc API description exists but is authentication-gated.
    status: 200
    url: https://cms.ausperbio.com/jzy-admin/v3/api-docs
  - status: 401
    url: https://cms.ausperbio.com/jzy-admin/doc.html
  - note: No such host in DNS. Same for developer. and docs. subdomains.
    status: 0
    url: https://api.ausperbio.com/
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'AusperBio — AusperBio Therapeutics, Inc. in the United States and Ausper Biopharma Co., Ltd. (杭州浩博医药有限公司) in Hangzhou, China — is a clinical-stage biopharmaceutical company founded in 2019 that develops oligonucleotide and targeted delivery technologies, with an initial focus on achieving a functional cure for chronic hepatitis B infection. Its proprietary Med-Oligo antisense oligonucleotide (ASO) platform pairs novel ASO design and optimization with targeted delivery conjugation chemistry, and its Au-HALO hepatocyte-targeting delivery technology extends the same modular approach to siRNA. The lead candidate AHB-137 is an unconjugated ASO that completed enrollment in two Phase II trials and received China CDE clearance to enter Phase III; a second clinical candidate, AHB-171, is a hepatocyte-targeted siRNA. The company has raised more than $200M across Series B, B+ and B2 rounds from investors including Qiming Venture Partners, HanKang Capital, CDH Investments, Sherpa Capital,
  YuanBio Venture Capital and Genesis Capital. AusperBio sells therapeutics, not software: it publishes no developer program, no public API, no SDK and no machine-readable API contract. Its only machine-readable surface is the private Spring Boot CMS backend that renders ausperbio.com, whose springdoc API description is correctly locked behind authentication.'
image: https://www.ausperbio.com/favicon.ico
layout: provider
modified: '2026-08-06'
name: AusperBio
nav: Providers
network: true
overview: 'AusperBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Biopharmaceutical, and Life Sciences.


  AusperBio''s developer surface includes engineering blog, product news, support, and 16 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ausperbio/ausperbio-2026-08-07T161949.png
security:
- kind: domain-security
  name: AusperBio Domain Security
  slug: ausperbio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ausperbio
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Biopharmaceutical
- Life Sciences
- Therapeutics
- Oligonucleotide
- Antisense Oligonucleotide
- siRNA
- Clinical Trials
- Hepatitis B
- Drug Development
- Health
- China
website: https://www.ausperbio.com/
---
