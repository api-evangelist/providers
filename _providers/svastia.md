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
  url: https://svastia.ai
- group: company
  title: ''
  type: About
  url: https://svastia.ai/about
- group: start
  title: ''
  type: Login
  url: https://svastia.ai/accounts/login_home/
- group: operate
  title: ''
  type: Support
  url: https://svastia.ai/accounts/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://svastia.ai/privacypolicy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/svastia/
- group: design
  href: https://artifacts.apis.io/svastia/conformance/svastia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/svastia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/svastia/security/svastia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svastia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/svastia/llms/svastia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/svastia-llms.txt
created: '2026-07-17'
description: Svastia (Svastia Genetics Inc.) is a precision-genomics and oncology data company that bundles clinical research products with cutting-edge bioinformatics to accelerate precision cancer therapy. It offers DNA/RNA sequencing, exome and gene-panel assays, immune (B/T-cell) repertoire sequencing, cell-based drug-efficacy screening, therapeutic-antibody development toolkits, and siRNA design, together with biomarker analytics (Tumor Mutational Burden, Microsatellite Instability) and clinical reporting based on ACMG/ASCO guidelines. Svastia serves hospitals, diagnostics labs, researchers, and CROs, and runs a bespoke clinical/genetic data-collection service across a hospital network, with HL7-FHIR data exchange between EHR and Clinical Trial Management Systems. Products are delivered through a login-gated web portal; the company does not publish a public developer API. Backed by 500 Global; offices in San Francisco (USA) and Cambridge (UK).
image: https://svastia.ai/static/assets/img/favicon.ico
layout: provider
modified: '2026-07-21'
name: Svastia
nav: Providers
network: true
overview: 'Svastia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Oncology, Precision Medicine, and Bioinformatics.


  Svastia''s developer surface includes support and 8 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 12.1
      score: 7.6
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/svastia/svastia-2026-09-02T161329.png
security:
- kind: domain-security
  name: Svastia Domain Security
  slug: svastia-domain-security
  summary_line: TLSv1.3
slug: svastia
tags:
- Company
- Genomics
- Oncology
- Precision Medicine
- Bioinformatics
- Sequencing
- Clinical Trials
- Healthcare
- Life Sciences
- Cancer
website: https://svastia.ai
---
