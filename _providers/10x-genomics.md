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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.10xgenomics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.10xgenomics.com/support/software/cell-ranger/latest
- group: operate
  title: ''
  type: Support
  url: https://www.10xgenomics.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.10xgenomics.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/10XGenomics
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.10xgenomics.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.10xgenomics.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/10x-genomics/well-known/10x-genomics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/10x-genomics-security.txt
- group: agent
  href: https://artifacts.apis.io/10x-genomics/well-known/10x-genomics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/10x-genomics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/10x-genomics/security/10x-genomics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/10x-genomics-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.10xgenomics.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/10x-genomics/security/10x-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/10x-genomics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/10x-genomics/llms/10x-genomics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/10x-genomics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/10x-genomics/terms/10x-genomics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/10x-genomics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/10x-genomics/privacy/10x-genomics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/10x-genomics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/10x-genomics/eligibility/10x-genomics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/10x-genomics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/10x-genomics/ai-preferences/10x-genomics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/10x-genomics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/10x-genomics/data-license/10x-genomics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/10x-genomics-data-license.yml
created: '2026-07-17'
description: 10x Genomics is a life sciences technology company building instruments, reagents, and software that resolve biology at single-cell and spatial resolution. Its Chromium platform delivers single-cell gene expression, immune profiling, and multiomic analysis; its Visium and Xenium platforms deliver spatial transcriptomics and in situ single-cell spatial biology. The company supports researchers with analysis software (Cell Ranger, Space Ranger, Xenium Onboard Analysis, Loupe Browser), a cloud analysis platform, and open datasets. 10x Genomics does not publish a general-purpose public REST developer API; its developer surface is command-line analysis pipelines, file-format tooling, and open-source repositories on GitHub.
image: https://cdn.10xgenomics.com/image/upload/f_auto,q_auto/v1588029524/social-share-images/social-default.png
layout: provider
modified: '2026-07-17'
name: 10x Genomics
nav: Providers
network: true
overview: '10x Genomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Genomics, Single Cell, and Spatial Biology.


  10x Genomics'' developer surface includes documentation, support, engineering blog, and 15 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 17.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.73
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/10x-genomics/10x-genomics-2026-07-25T181057.png
security:
- kind: domain-security
  name: 10x Genomics Domain Security
  slug: 10x-genomics-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: 10x Genomics Vulnerability Disclosure
  slug: 10x-genomics-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 10x-genomics
tags:
- Company
- Health Tech
- Genomics
- Single Cell
- Spatial Biology
- Bioinformatics
- Life Sciences
- Sequencing
website: https://www.10xgenomics.com/
---
