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
  href: https://artifacts.apis.io/agnovos-bioscience/security/agnovos-bioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agnovos-bioscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agnovos.com/
- group: company
  title: ''
  type: About
  url: https://www.agnovos.com/en/about-us/about-agnovos/
- group: company
  title: ''
  type: Blog
  url: https://www.agnovos.com/en/news-events/
- group: operate
  title: ''
  type: Support
  url: https://www.agnovos.com/en/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.agnovos.com/en/faqs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agnovos.com/en/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agnovos.com/en/terms-of-use/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.agnovos.com/en/commitment-to-ethics/
- group: company
  title: ''
  type: Careers
  url: https://www.agnovos.com/en/careers/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/agnovos-bioscience_stock/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agnovos-bioscience
- group: commercial
  href: https://artifacts.apis.io/agnovos-bioscience/terms/agnovos-bioscience-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agnovos-bioscience-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agnovos-bioscience/privacy/agnovos-bioscience-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agnovos-bioscience-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agnovos-bioscience/eligibility/agnovos-bioscience-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agnovos-bioscience-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/agnovos-bioscience/data-license/agnovos-bioscience-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agnovos-bioscience-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: AgNovos Bioscience sells a physical implant and surgical kit (AGN1 / OSSURE LOEP), not software — its 432-URL Gatsby marketing site has no products, developer, docs or integration path in its own sitemap, api./developers./docs.agnovos.com do not resolve at all, and there is no agnovos GitHub organization or package on any registry.
  evidence:
  - status: 200
    url: https://www.agnovos.com/sitemap-0.xml
  - status: 404
    url: https://www.agnovos.com/openapi.json
  - status: 404
    url: https://www.agnovos.com/llms.txt
  - status: 404
    url: https://www.agnovos.com/.well-known/agent-card.json
  - status: 404
    url: https://www.agnovos.com/.well-known/security.txt
  - status: 0
    url: https://api.agnovos.com/
  - status: 404
    url: https://api.github.com/orgs/agnovos
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'AgNovos Bioscience is a privately held medical technology company developing novel treatments for bone disease, founded in 2012 with offices in New York, Rockville (Maryland), Frankfurt and Dallas. Its lead technology is AGN1, a proprietary triphasic, calcium-based, osteoconductive implant material delivered through the OSSURE Local Osteo-Enhancement Procedure (LOEP) — a minimally invasive procedure intended to immediately, substantially and durably increase the density and strength of osteoporotic bone at sites of highest fracture risk. The company runs an active clinical program (CONFIRM, RECONFIRM, RESTORE and GRACE trials) and sponsors the ESCEO-AgNovos Young Investigator Award. AgNovos ships a physical implant and surgical kit, not software: its public web presence is a corporate and clinical-communications site with no developer program, no public API, and no machine-readable interface of any kind.'
image: https://www.agnovos.com/icons/icon-512x512.png
layout: provider
modified: '2026-08-06'
name: AgNovos Bioscience
nav: Providers
network: true
overview: 'AgNovos Bioscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Life Sciences, and Biotechnology.


  AgNovos Bioscience''s developer surface includes engineering blog, support, FAQ, and 13 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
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
screenshot: https://apis.io/screenshots/agnovos-bioscience/agnovos-bioscience-2026-08-07T161038.png
security:
- kind: domain-security
  name: AgNovos Bioscience Domain Security
  slug: agnovos-bioscience-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agnovos-bioscience
tags:
- Company
- Medical Devices
- Healthcare
- Life Sciences
- Biotechnology
- Orthopedics
- Bone Health
- Osteoporosis
- Regenerative Medicine
- Clinical Research
website: https://www.agnovos.com/
---
