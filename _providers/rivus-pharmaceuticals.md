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
  href: https://artifacts.apis.io/rivus-pharmaceuticals/security/rivus-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rivus-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rivuspharma.com/
- group: company
  title: ''
  type: About
  url: https://www.rivuspharma.com/about/
- group: company
  title: ''
  type: News
  url: https://www.rivuspharma.com/news/
- group: company
  title: ''
  type: Careers
  url: https://www.rivuspharma.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rivuspharma.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rivuspharma.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rivus-pharmaceuticals
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/rivus-pharmaceuticals_stock/
- group: agent
  href: https://artifacts.apis.io/rivus-pharmaceuticals/well-known/rivus-pharmaceuticals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rivus-pharmaceuticals-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rivus-pharmaceuticals/llms/rivus-pharmaceuticals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rivus-pharmaceuticals-llms.txt
- group: commercial
  href: https://artifacts.apis.io/rivus-pharmaceuticals/terms/rivus-pharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rivus-pharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rivus-pharmaceuticals/privacy/rivus-pharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rivus-pharmaceuticals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rivus-pharmaceuticals/eligibility/rivus-pharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rivus-pharmaceuticals-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rivus-pharmaceuticals/ai-preferences/rivus-pharmaceuticals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rivus-pharmaceuticals-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rivus-pharmaceuticals/data-license/rivus-pharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rivus-pharmaceuticals-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Rivus Pharmaceuticals is a clinical-stage biopharmaceutical company whose product is a drug (HU6) rather than software — the public site carries only About, Focus, Pipeline, News and Careers, no api./developer./docs./portal./app./status. host resolves for rivuspharma.com, no Rivus GitHub organisation exists under any plausible name, and every spec-discovery and /.well-known/ path returns a genuine 404 on both the apex and www hosts (the site root returns 200 and a deliberate control path also returns 404, so these are real absences, not a soft-404 catch-all).
  evidence:
  - status: 404
    url: https://www.rivuspharma.com/openapi.json
  - status: 404
    url: https://www.rivuspharma.com/.well-known/agent-card.json
  - status: 404
    url: https://www.rivuspharma.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/rivuspharma
  - status: 200
    url: https://www.rivuspharma.com/
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Rivus Pharmaceuticals is a privately held clinical-stage biopharmaceutical company founded in 2019, with corporate offices in South San Francisco, California and research operations in Charlottesville, Virginia. Grounded in mitochondrial biology, it develops oral small-molecule controlled metabolic accelerators for obesity and associated cardio-metabolic disease. Lead candidate HU6 is in Phase 2 development for metabolic dysfunction-associated steatohepatitis (MASH) and has reported Phase 2a data in obesity-related heart failure with preserved ejection fraction (HFpEF); RV-8451, an oral non-peptide GLP-1 receptor agonist for obesity, is in IND-enabling studies. Rivus is a therapeutics developer, not a software or technology vendor: it publishes no developer program, public API, SDK or machine-readable specification of any kind.'
image: https://www.rivuspharma.com/themes/default/images/logo.svg
layout: provider
modified: '2026-08-05'
name: Rivus Pharmaceuticals
nav: Providers
network: true
overview: 'Rivus Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Clinical Trials.


  Rivus Pharmaceuticals'' developer surface includes product news and 15 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/rivus-pharmaceuticals/rivus-pharmaceuticals-2026-09-02T153938.png
security:
- kind: domain-security
  name: Rivus Pharmaceuticals Domain Security
  slug: rivus-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rivus-pharmaceuticals
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Clinical Trials
- Healthcare
- Drug Development
- Metabolic Health
website: https://www.rivuspharma.com/
---
