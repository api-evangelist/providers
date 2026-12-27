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
artifact_total: 13
common:
- group: company
  title: ''
  type: Blog
  url: https://www.roche.com/stories
- group: auth
  href: https://artifacts.apis.io/roche/security/roche-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roche-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roche/security/roche-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roche-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/roche
- group: company
  title: ''
  type: Website
  url: https://www.roche.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Roche
- group: start
  title: ''
  type: DiagnosticsPortal
  url: https://diagnostics.roche.com/
- group: other
  title: ''
  type: NavifyPlatform
  url: https://navify.roche.com/
- group: start
  title: ''
  type: SuppliersPortal
  url: https://suppliers.roche.com/
- group: design
  href: https://artifacts.apis.io/roche/vocabulary/roche-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roche-vocabulary.yml
- group: other
  title: ''
  type: ProductPage
  url: https://github.com/Roche/pyreadstat
- group: other
  title: ''
  type: ProductPage
  url: https://github.com/Roche/foxops
- group: other
  title: ''
  type: ProductPage
  url: https://github.com/Roche/OligoGym
created: '2026-05-05'
description: 'F. Hoffmann-La Roche is a Swiss multinational healthcare company with two divisions: Roche Pharma and Roche Diagnostics. Roche does not publish a general public developer API but exposes interoperability through the navify diagnostics platform, the cobas infinity laboratory software, and an open-source GitHub presence focused on data-science tooling such as pyreadstat, foxops, and OligoGym.'
features:
- description: pyreadstat reads/writes SAS, SPSS, and Stata files used in regulated clinical studies
  name: Clinical Data File Interop
- description: foxops keeps repo templates synchronized across an org with a REST service
  name: GitOps Templating
- description: OligoGym provides featurization and modeling for nucleic-acid therapeutics
  name: Oligonucleotide ML Toolkit
- description: navify provides Roche Diagnostics digital and algorithm services
  name: Diagnostics Platform
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roche.png
integrations:
- description: pyreadstat integrates with both major Python dataframe libraries
  name: pandas and polars
- description: foxops integrates with GitLab and provides a Terraform provider
  name: GitLab and Terraform
- description: Roche Diagnostics participates in healthcare interoperability standards
  name: HL7 / FHIR
jsonld:
- class_count: 8
  name: Roche Context
  property_count: 0
  slug: roche-context
layout: provider
modified: '2026-10-06'
name: Roche
nav: Providers
network: true
overview: 'Roche is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Biotechnology, Healthcare, and Diagnostics.


  The Roche catalog on APIs.io includes 1 JSON-LD context.


  Roche''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 12.1
      score: 15.4
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roche/roche-2026-06-20T193147.png
security:
- kind: domain-security
  name: Roche Domain Security
  slug: roche-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Roche Vulnerability Disclosure
  slug: roche-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: roche
tags:
- Pharmaceuticals
- Biotechnology
- Healthcare
- Diagnostics
use_cases:
- description: Load SAS/SPSS/Stata files from clinical trials into modern Python pipelines
  name: Clinical Data Ingestion
- description: Roll out consistent CI/CD and project scaffolds across many repos
  name: Repository Standardization
- description: Predict oligonucleotide properties to support drug discovery research
  name: Therapeutic Discovery
website: https://www.roche.com/
---
