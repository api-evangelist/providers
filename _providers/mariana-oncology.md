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
  href: https://artifacts.apis.io/mariana-oncology/security/mariana-oncology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mariana-oncology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marianaoncology.com/
- group: company
  title: ''
  type: Blog
  url: https://marianaoncology.com/news/
- group: operate
  title: ''
  type: Contact
  url: https://marianaoncology.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marianaoncology.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marianaoncology.com/privacy-statement/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marianaoncology
- group: other
  title: Novartis AG
  type: ParentCompany
  url: https://www.novartis.com/
- group: other
  title: Novartis in the API Evangelist Network
  type: ParentCompanyProfile
  url: https://github.com/api-evangelist/novartis
- group: other
  title: Mariana Oncology to be Acquired by Novartis
  type: AcquisitionAnnouncement
  url: https://marianaoncology.com/news/mariana-oncology-to-be-acquired-by-novartis-to-advance-precision-radiopharmaceuticals-to-treat-cancer/
- group: commercial
  href: https://artifacts.apis.io/mariana-oncology/terms/mariana-oncology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mariana-oncology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mariana-oncology/privacy/mariana-oncology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mariana-oncology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mariana-oncology/eligibility/mariana-oncology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mariana-oncology-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mariana-oncology/data-license/mariana-oncology-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mariana-oncology-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: Mariana Oncology, a Novartis company, is a preclinical-stage radioligand-therapy developer whose entire web presence is a 23-URL Gatsby marketing site (sitemap-0.xml) with no developer, docs or API section; api./developer./docs./portal.marianaoncology.com are NXDOMAIN, there is no GitHub organization under any spelling of the name, and every contract-discovery path on the one live host returns the site's 404 shell.
  evidence:
  - status: 404
    url: https://marianaoncology.com/openapi.json
  - status: 404
    url: https://marianaoncology.com/.well-known/agent-card.json
  - status: 404
    url: https://marianaoncology.com/graphql
  - status: 200
    url: https://marianaoncology.com/sitemap-0.xml
  - status: 404
    url: https://api.github.com/orgs/mariana-oncology
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: 'Mariana Oncology, a Novartis company, is a Watertown, Massachusetts biotechnology company developing precision radioligand therapies (RLTs) — targeted radiopharmaceuticals that deliver alpha- and beta-emitting radioisotopes selectively to tumor cells while sparing healthy tissue. Its pipeline pursues solid-tumor targets including DLL3-expressing small cell lung cancer (MC-339), alongside breast and prostate programs, and it operates a Radioligand Therapy Innovation Center of Excellence for radiochemistry, isotope handling and clinical supply. Founded in 2020 and acquired by Novartis in May 2024, Mariana Oncology is a therapeutics developer, not a software vendor: it publishes no developer program, no public API, and no machine-readable interface of any kind.'
image: https://marianaoncology.com/mariana-og-image.png
layout: provider
modified: '2026-08-25'
name: Mariana Oncology
nav: Providers
network: true
overview: 'Mariana Oncology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Radiopharmaceuticals.


  Mariana Oncology''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 9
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
  previous_composite: 10.6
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
screenshot: https://apis.io/screenshots/mariana-oncology/mariana-oncology-2026-09-02T150434.png
security:
- kind: domain-security
  name: Mariana Oncology Domain Security
  slug: mariana-oncology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mariana-oncology
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Radiopharmaceuticals
- Radioligand Therapy
- Life Sciences
- Healthcare
- Clinical Research
website: https://marianaoncology.com/
---
