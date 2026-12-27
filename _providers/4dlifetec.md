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
  type: Blog
  url: https://4dlifetec.com/the-company/news/
- group: company
  title: ''
  type: Website
  url: https://4dlifetec.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://4dlifetec.com/general-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://4dlifetec.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/4d-lifetec-ag
- group: auth
  href: https://artifacts.apis.io/4dlifetec/security/4dlifetec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4dlifetec-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/4dlifetec/terms/4dlifetec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/4dlifetec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/4dlifetec/privacy/4dlifetec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/4dlifetec-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/4dlifetec/eligibility/4dlifetec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/4dlifetec-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/4dlifetec/data-license/4dlifetec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/4dlifetec-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: 4D Lifetec AG sells a CE-marked in-vitro diagnostic blood test and the instrument that runs it — its only software, 4D LifeAI, is the image-scoring application embedded in the 4D Lifechamber device — and its entire web presence is an eight-page SilverStripe marketing and investor-relations site whose own sitemap.xml lists no developer, documentation or API page, with /openapi.json, /swagger.json, /api-docs, /graphql, /llms.txt and all nine probed /.well-known/ paths returning the site's 404 on both 4dlifetec.com and www, no api/docs/developer/portal/app subdomain resolving in DNS, and no GitHub organization under the name.
  evidence:
  - status: 200
    url: https://4dlifetec.com/
  - status: 200
    url: https://4dlifetec.com/sitemap.xml
  - status: 404
    url: https://4dlifetec.com/openapi.json
  - status: 404
    url: https://4dlifetec.com/graphql
  - status: 404
    url: https://4dlifetec.com/llms.txt
  - status: 404
    url: https://4dlifetec.com/.well-known/agent-card.json
  - status: 404
    url: https://www.4dlifetec.com/.well-known/agent.json
  - status: 404
    url: https://api.github.com/orgs/4dlifetec
  reason: not-a-software-company
  state: none
created: '2026-09-05'
description: 4D Lifetec AG is a Swiss in-vitro diagnostics company headquartered at Gewerbestrasse 8, 6330 Cham, Switzerland, developing the 4D Lifetest — a non-invasive, immuno-oncological blood test for the early detection of cancer. The test reads a proprietary DNA Damage Sensitivity (DDS) biomarker from a liquid biopsy using single-cell gel electrophoresis (the comet assay), run on the company's own 4D Lifechamber instrument for a fully automated and standardized procedure and scored by 4D LifeAI, its trained image analysis software. The flagship product is 4D Lifetest Lung Dx, with 4D Lifetest Breast Dx, Prostate Dx and Colon Dx as further assays in the same platform, and the company holds patent protection across the US, Europe, China and other territories. 4D Lifetec is a diagnostics manufacturer and laboratory-services company, not a software vendor. Its public web presence is an eight-page SilverStripe marketing and investor-relations site with no developer portal, no API reference,
  no SDKs, no public GitHub organization and no machine-readable specification of any kind; probing every documented contract location on 4dlifetec.com — /openapi.json, /swagger.json, /api-docs, /graphql, /llms.txt and the full /.well-known/ path list — returned the site's SilverStripe 404 page in every case, and no api, docs, developer, portal or app subdomain resolves in DNS. The only software the company describes, 4D LifeAI, is embedded in the instrument rather than exposed as a service.
image: https://4dlifetec.com/themes/base/images/4D_Lifetec_Logo.svg
layout: provider
modified: '2026-10-06'
name: 4D Lifetec
nav: Providers
network: true
overview: '4D Lifetec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Diagnostics, Oncology, and Life Sciences.


  4D Lifetec''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 4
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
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
screenshot: https://apis.io/screenshots/4dlifetec/4dlifetec-2026-10-11T092115.png
security:
- kind: domain-security
  name: 4D Lifetec Domain Security
  slug: 4dlifetec-domain-security
  summary_line: TLSv1.3
slug: 4dlifetec
tags:
- Company
- Healthcare
- Diagnostics
- Oncology
- Life Sciences
- Biotechnology
- Laboratory
- Medical Devices
- Switzerland
website: https://4dlifetec.com/
---
