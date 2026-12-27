---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/bostongene/llms/bostongene-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bostongene-llms.txt
- group: build
  href: https://artifacts.apis.io/bostongene/packages/bostongene-packages.yml
  title: ''
  type: Packages
  url: packages/bostongene-packages.yml
- group: design
  href: https://artifacts.apis.io/bostongene/conformance/bostongene-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bostongene-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bostongene/scopes/bostongene-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bostongene-scopes.yml
- group: auth
  href: https://artifacts.apis.io/bostongene/authentication/bostongene-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bostongene-authentication.yml
- group: agent
  href: https://artifacts.apis.io/bostongene/well-known/bostongene-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bostongene-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bostongene/security/bostongene-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bostongene-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bostongene.com/
- group: start
  title: ''
  type: Portal
  url: https://bostongene.my.site.com/
- group: start
  title: ''
  type: Login
  url: https://bostongene.my.site.com/s/login/
- group: start
  title: ''
  type: SignUp
  url: https://bostongene.com/new-account-request
- group: other
  title: ''
  type: Technology
  url: https://bostongene.com/technology
- group: other
  title: ''
  type: Products
  url: https://bostongene.com/providers
- group: other
  title: ''
  type: Services
  url: https://bostongene.com/biopharma
- group: company
  title: ''
  type: Blog
  url: https://bostongene.com/news-and-publications/news
- group: other
  title: ''
  type: Publications
  url: https://bostongene.com/news-and-publications/publications
- group: auth
  title: ''
  type: Compliance
  url: https://bostongene.com/news-and-publications/documents
- group: operate
  title: ''
  type: Support
  url: https://bostongene.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BostonGene
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bostongene.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bostongene.com/privacy-policy
- group: commercial
  title: ''
  type: PrivacyPractices
  url: https://bostongene.com/privacy-practices
- group: company
  title: ''
  type: Careers
  url: https://bostongene.com/about-us/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bostongene
- group: other
  title: ''
  type: X
  url: https://x.com/BostonGeneCorp
- group: other
  title: ''
  type: Forge
  url: https://forgeglobal.com/bostongene_stock/
- group: commercial
  href: https://artifacts.apis.io/bostongene/terms/bostongene-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bostongene-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bostongene/privacy/bostongene-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bostongene-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bostongene/compliance/bostongene-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bostongene-compliance.yml
- group: other
  href: https://artifacts.apis.io/bostongene/eligibility/bostongene-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bostongene-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bostongene/data-license/bostongene-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bostongene-data-license.yml
created: '2026-08-02'
description: BostonGene is a Waltham, Massachusetts precision-oncology company that combines an in-house CLIA-certified and CAP-accredited clinical laboratory with an AI-powered bioinformatics platform. It integrates whole-exome and whole-transcriptome sequencing, liquid biopsy (cfDNA/cfRNA), single-cell RNA sequencing, flow cytometry, spatial proteomics and digital pathology into multimodal molecular and immune profiling. Its clinical products include the Tumor Portrait test, immune system profiling, an immunohistochemistry (IHC) test and an Unknown Primary test; its biopharma services cover target analysis, biomarker discovery, clinical trial support, drug indication expansion and unmet-need identification. BostonGene publishes open-source research software (Kassandra cell deconvolution, Molecular Functional Portraits, pyigmap) on GitHub, but exposes no public developer API, SDK or API documentation; clinician ordering and report delivery run through an authenticated Salesforce Experience
  Cloud customer portal.
image: https://bostongene.com/public/images/BostonGene-Logo.svg
layout: provider
modified: '2026-08-02'
name: BostonGene
nav: Providers
network: true
overview: 'BostonGene is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Precision Medicine, and Genomics.


  BostonGene''s developer surface includes authentication, developer portal, signup flow, engineering blog, support, and 26 more developer resources.'
random_paper: 36
scopes:
- name: BostonGene Scopes
  scope_count: 36
  slug: bostongene-scopes
  summary_line: 36 scopes · authorizationCode
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.21
      facet: regulatory
      mean: 12.1
      score: 20.2
      weight: 0.15
    base: 20.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 24.4
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bostongene/bostongene-2026-08-07T162736.png
security:
- kind: authentication
  name: BostonGene Authentication
  slug: bostongene-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: BostonGene Domain Security
  slug: bostongene-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bostongene
tags:
- Company
- Healthcare
- Oncology
- Precision Medicine
- Genomics
- Bioinformatics
- Artificial Intelligence
- Diagnostics
- Life Sciences
- Clinical Laboratory
website: https://bostongene.com/
---
