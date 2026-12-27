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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://biomodal.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://software-docs.biomodal.com/en/latest/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://biomodal.com/documentation/
- group: company
  title: ''
  type: Blog
  url: https://biomodal.com/news/
- group: operate
  title: ''
  type: Support
  url: https://biomodal.com/contact/
- group: start
  title: ''
  type: Login
  url: https://app.biomodal.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biomodal.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biomodal.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/biomodal/cli/biomodal-cli.yml
  title: ''
  type: CLI
  url: cli/biomodal-cli.yml
- group: auth
  href: https://artifacts.apis.io/biomodal/security/biomodal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biomodal-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/biomodal/terms/biomodal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biomodal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biomodal/privacy/biomodal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biomodal-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/biomodal/data-license/biomodal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biomodal-data-license.yml
created: '2026-07-17'
description: Biomodal (formerly Cambridge Epigenetix) is a Cambridge, UK genomics and epigenetics company whose duet multiomics solutions capture genetic and epigenetic information from a single low-input DNA sample in one experiment, giving researchers access to the six-base genome (the four canonical bases plus 5-methylcytosine and 5-hydroxymethylcytosine). Its products include the duet multiomics solution evoC and duet +modC library-prep assays, the biomodal CLI and duet post-sequencing pipeline (alignment, methylation quantification, and variant calling), and the modality XPLR analysis software. The technology is applied to cancer and liquid-biopsy research, neurodegenerative disease, aging, precision medicine, and non-invasive prenatal testing. Biomodal is a portfolio company of GV (Google Ventures) and was added to the API Evangelist network as a life-sciences provider profile.
image: https://biomodal.com/wp-content/uploads/2023/05/biomodal-social-share.webp
layout: provider
modified: '2026-07-18'
name: Biomodal
nav: Providers
network: true
overview: 'Biomodal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Genomics, Epigenetics, and Multiomics.


  Biomodal''s developer surface includes documentation, engineering blog, support, CLI, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 19.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.7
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
screenshot: https://apis.io/screenshots/biomodal/biomodal-2026-07-25T203048.png
security:
- kind: domain-security
  name: Biomodal Domain Security
  slug: biomodal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: biomodal
tags:
- Company
- Life Sciences
- Genomics
- Epigenetics
- Multiomics
- DNA Sequencing
- Bioinformatics
- Precision Medicine
website: https://biomodal.com
---
