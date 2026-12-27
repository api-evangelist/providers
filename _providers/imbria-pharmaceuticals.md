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
  href: https://artifacts.apis.io/imbria-pharmaceuticals/security/imbria-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imbria-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imbria.com/
- group: company
  title: ''
  type: About
  url: https://imbria.com/our-story/
- group: company
  title: ''
  type: Blog
  url: https://imbria.com/investors-media/press-releases/
- group: company
  title: ''
  type: BlogRSS
  url: https://imbria.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://imbria.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imbria.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imbria.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/imbria/
- group: agent
  href: https://artifacts.apis.io/imbria-pharmaceuticals/llms/imbria-pharmaceuticals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imbria-pharmaceuticals-llms.txt
- group: commercial
  href: https://artifacts.apis.io/imbria-pharmaceuticals/terms/imbria-pharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imbria-pharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imbria-pharmaceuticals/privacy/imbria-pharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imbria-pharmaceuticals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imbria-pharmaceuticals/eligibility/imbria-pharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imbria-pharmaceuticals-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/imbria-pharmaceuticals/ai-preferences/imbria-pharmaceuticals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/imbria-pharmaceuticals-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/imbria-pharmaceuticals/data-license/imbria-pharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/imbria-pharmaceuticals-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: Imbria Pharmaceuticals is a private clinical-stage biopharma developing ninerafaxstat for cardiovascular disease; imbria.com is a WordPress marketing site whose only machine-readable surface is the default WordPress core REST API at /wp-json/, and every developer-program path probed (/developers, /docs, /api, /openapi.json, /graphql, /llms.txt, /apis.json and eight /.well-known/ documents) returned the site's standard 404.
  evidence:
  - status: 404
    url: https://imbria.com/developers
  - status: 404
    url: https://imbria.com/openapi.json
  - status: 404
    url: https://imbria.com/.well-known/api-catalog
  - status: 404
    url: https://imbria.com/.well-known/agent-card.json
  - status: 200
    url: https://imbria.com/wp-json
  - status: 404
    url: https://github.com/imbria
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: Imbria Pharmaceuticals is a private, clinical-stage biopharmaceutical company based in the Boston area that is developing novel cardiovascular therapies targeting cardiac energy metabolism. Its lead candidate, ninerafaxstat, is a first-in-class partial fatty acid oxidation (pFOX) inhibitor designed to shift myocardial substrate utilization toward glucose oxidation, generating more ATP per unit of oxygen consumed and improving cardiac metabolic efficiency without affecting heart rate, rhythm, ejection fraction or blood pressure. Ninerafaxstat is in the global FORTITUDE-HCM Phase 2b trial (NCT07023614) for symptomatic non-obstructive hypertrophic cardiomyopathy (nHCM), which has no approved treatments, and holds FDA Orphan Drug Designation for that indication; a Phase 2b in cardiometabolic HFpEF is planned. The company is backed by RA Capital, SV Health Investors, Deep Track Capital, Catalio Capital Management, AN Ventures and Cytokinetics. Imbria is a therapeutics developer,
  not a software vendor, and publishes no public API, developer portal, SDK or machine-readable API contract.
image: https://imbria.com/wp-content/uploads/2025/09/imbria_logo-1.svg
layout: provider
modified: '2026-08-22'
name: Imbria Pharmaceuticals
nav: Providers
network: true
overview: 'Imbria Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Life Sciences, and Cardiovascular.


  Imbria Pharmaceuticals'' developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.81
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.8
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
screenshot: https://apis.io/screenshots/imbria-pharmaceuticals/imbria-pharmaceuticals-2026-09-02T145833.png
security:
- kind: domain-security
  name: Imbria Pharmaceuticals Domain Security
  slug: imbria-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imbria-pharmaceuticals
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Life Sciences
- Cardiovascular
- Clinical Trials
- Drug Development
- Healthcare
- Therapeutics
website: https://imbria.com/
---
