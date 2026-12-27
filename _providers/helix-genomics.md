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
api_count: 3
apis:
- description: Partner-gated programmatic access to Helix Exome+ sequencing data - more than 100 million base pairs including SNPs, indels, and copy number variants, with panel-grade coverage of clinically important
  name: Helix Genomics API
  slug: helix-genomics-api
- description: Partner-gated ancestry results derived from a participant's Exome+ sequence - continental ancestry across 6 global populations or regional ancestry across 26+ populations. Access is provisioned throug
  name: Helix Ancestry API
  slug: helix-ancestry-api
- description: Partner-gated user-specific results for hundreds of genetic traits and conditions, ranging from single-marker traits to complex polygenic risk scores computed with machine-learning models over Helix E
  name: Helix Insight API
  slug: helix-insight-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/helix-genomics/security/helix-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helix-genomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helix.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/my-helix
- group: docs
  title: ''
  type: Documentation
  url: https://genomics.helix.com/
created: '2026-07-05'
description: Helix is a population genomics company operating an end-to-end precision health platform - a proprietary Exome+ next-generation sequencing assay, a CLIA/CAP-certified clinical lab, and bioinformatics tooling - that enables health systems, life sciences companies, and payers to integrate genomic data into clinical care and research at population scale. Through its DNA Product Studio, Helix exposes a partner-gated developer surface - a Genomics API (direct programmatic access to 100M+ base pairs including SNPs, indels, and copy number variants with panel-grade coverage of actionable genes), an Ancestry API (continental ancestry for 6 global populations or regional ancestry for 26+ populations), and an Insight API (user-specific results for hundreds of traits and conditions, from single-marker traits to machine-learning polygenic risk scores) - alongside Embedded Apps and an App Acceleration Framework for building white-label DNA products. API access is enterprise/partner-gated
  and provisioned through Helix partnerships; there is no public self-serve developer portal or openly published API specification, so the API surface below is modeled from Helix's public product documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/helix-genomics.png
layout: provider
modified: '2026-07-05'
name: Helix
nav: Providers
network: true
overview: 'Helix is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Genomics, Population Genomics, Sequencing, Exome, and Precision Health.


  Helix''s developer surface includes documentation and 3 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 7.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.63
  coverage:
    artifact_dirs: 4
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helix-genomics/helix-genomics-2026-07-25T220915.png
security:
- kind: domain-security
  name: Helix Domain Security
  slug: helix-genomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helix-genomics
tags:
- Genomics
- Population Genomics
- Sequencing
- Exome
- Precision Health
- Bioinformatics
- Healthcare
- DNA
- Partner API
website: https://www.helix.com
---
