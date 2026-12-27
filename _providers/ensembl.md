---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Ensembl REST API (v15.12) provides language-agnostic HTTP access to genome annotation data across hundreds of vertebrate and eukaryotic species. It exposes 19 endpoint categories covering genome s
  name: Ensembl REST API
  slug: rest-api
artifact_total: 5
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Ensembl/ensembl-rest/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Ensembl/.github/blob/master/CODE_OF_CONDUCT.md
- group: auth
  href: https://artifacts.apis.io/ensembl/security/ensembl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ensembl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ensembl.org
- group: docs
  title: ''
  type: Documentation
  url: https://rest.ensembl.org/documentation
- group: operate
  title: ''
  type: RateLimits
  url: https://github.com/Ensembl/ensembl-rest/wiki/Rate-Limits
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ensembl
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Ensembl/ensembl-rest
- group: learn
  title: ''
  type: Tutorial
  url: https://github.com/Ensembl/rest-api-jupyter-course
- group: commercial
  title: ''
  type: License
  url: https://github.com/Ensembl/ensembl-rest/blob/main/LICENSE
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ensembl.org/info/about/legal/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ebi.ac.uk/data-protection/ensembl/privacy-notice
- group: commercial
  href: https://artifacts.apis.io/ensembl/plans/ensembl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ensembl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ensembl/rate-limits/ensembl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ensembl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ensembl/finops/ensembl-finops.yml
  title: ''
  type: FinOps
  url: finops/ensembl-finops.yml
created: '2026-06-13'
description: Ensembl is a genome annotation database and browser maintained by the European Bioinformatics Institute (EMBL-EBI) and the Wellcome Sanger Institute. It provides comprehensive genome data for vertebrates and other eukaryotic organisms, covering gene annotation, variant data, regulatory features, comparative genomics, and evolutionary analysis across hundreds of species. The Ensembl REST API offers language-agnostic HTTP access to this genome data without requiring local database installations or Perl API dependencies.
finops:
- has_sources: true
  method: generated
  name: Ensembl Finops
  primary_unit: ''
  service_category: Bioinformatics / Genomics Data
  slug: ensembl-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ensembl.png
layout: provider
modified: '2026-06-13'
name: Ensembl
nav: Providers
network: true
overview: 'Ensembl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Genomics, Bioinformatics, Genome Annotation, Variant Annotation, and Comparative Genomics.


  Ensembl''s developer surface includes documentation, tutorials, and 13 more developer resources.'
plans:
- name: Ensembl Plans Pricing
  plan_count: 1
  slug: ensembl-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Ensembl Rate Limits
  slug: ensembl-rate-limits
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 12.1
      score: 3.3
      weight: 0.15
    base: 13.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ensembl/ensembl-2026-06-20T180726.png
security:
- kind: domain-security
  name: Ensembl Domain Security
  slug: ensembl-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ensembl
tags:
- Genomics
- Bioinformatics
- Genome Annotation
- Variant Annotation
- Comparative Genomics
- Life Sciences
- REST API
website: https://www.ensembl.org
---
