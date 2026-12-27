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
  href: https://artifacts.apis.io/electra-therapeutics/security/electra-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electra-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/electra-therapeutics/llms/electra-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electra-therapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://electra-therapeutics.com/
- group: other
  title: ''
  type: Research
  url: https://electra-therapeutics.com/publications/
- group: other
  title: ''
  type: Team
  url: https://electra-therapeutics.com/leadership/
- group: company
  title: ''
  type: Careers
  url: https://electra-therapeutics.com/career-opportunities/
- group: operate
  title: ''
  type: Contact
  url: https://electra-therapeutics.com/contact/
- group: company
  title: ''
  type: News
  url: https://electra-therapeutics.com/news/
- group: company
  title: ''
  type: Blog
  url: https://electra-therapeutics.com/news/
- group: company
  title: ''
  type: BlogFeeds
  url: https://electra-therapeutics.com/news/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://electra-therapeutics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://electra-therapeutics.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/electra-tx
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/electra-therapeutics_stock/
- group: commercial
  href: https://artifacts.apis.io/electra-therapeutics/terms/electra-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/electra-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/electra-therapeutics/privacy/electra-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/electra-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/electra-therapeutics/eligibility/electra-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/electra-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/electra-therapeutics/ai-preferences/electra-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/electra-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/electra-therapeutics/data-license/electra-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/electra-therapeutics-data-license.yml
created: '2026-08-04'
description: Electra Therapeutics is a clinical-stage biotechnology company in South San Francisco, California, founded in 2018 and pioneering first-in-class antibody therapies directed at signal regulatory proteins (SIRP) for immunological diseases and cancer. Its lead candidate, ELA026 (ipsoprubart), is a monoclonal antibody targeting SIRP-alpha/beta1/gamma on myeloid cells and T lymphocytes to selectively deplete the pathological immune cells that drive the cytokine storm in secondary hemophagocytic lymphohistiocytosis (sHLH); it is in the pivotal SURPASS Phase 2/3 study. A second SIRP-targeted program, ELA822, is directed at activated T lymphocytes for immunology and inflammation indications. The company has raised roughly $267M from investors including OrbiMed, Nextech Invest, EQT Life Sciences and Westlake Village BioPartners. Electra publishes a corporate website, pipeline, publications, clinical-trial and news pages, but no public developer program, API documentation, or machine-readable
  API contract of any kind.
image: https://electra-therapeutics.com/wp-content/uploads/2022/01/Electra_Logo_White_wOrange_Dot.png
layout: provider
modified: '2026-08-04'
name: Electra Therapeutics
nav: Providers
network: true
overview: 'Electra Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Immunology.


  Electra Therapeutics'' developer surface includes product news, engineering blog, and 17 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.33
  coverage:
    artifact_dirs: 13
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
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/electra-therapeutics/electra-therapeutics-2026-08-07T164815.png
security:
- kind: domain-security
  name: Electra Therapeutics Domain Security
  slug: electra-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: electra-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Immunology
- Oncology
- Clinical Trials
- Antibody Therapeutics
- Healthcare
website: https://electra-therapeutics.com/
---
