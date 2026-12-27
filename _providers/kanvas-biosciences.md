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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/kanvas-biosciences/security/kanvas-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanvas-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kanvasbio.com
- group: company
  title: ''
  type: Blog
  url: https://www.kanvasbio.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.kanvasbio.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kanvasbio.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/kanvas-biosciences/privacy/kanvas-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kanvas-biosciences-privacy-policy.yml
created: '2026-07-17'
description: Kanvas Biosciences is a spatial biology company building a microbiome drug screening, discovery, and manufacturing platform to accelerate development of next-generation live biotherapeutics. Its proprietary High-Phylogenetic-Resolution Spatial Mapping (HiPR-Map) platform uses oligonucleotide probes targeting ribosomal and messenger RNA to visualize microbial identity and cellular function within tissue across all kingdoms of life, illuminating host-microbiome interactions. The company advances a microbiome-based immuno-oncology pipeline (lead candidate KAN-001) and operates GMP manufacturing. Backed by DCVC. Added to the API Evangelist network as a portfolio-company profile; the enrichment pass found no public developer API, SDK, or well-known discovery surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kanvas-biosciences.png
layout: provider
modified: '2026-07-19'
name: Kanvas Biosciences
nav: Providers
network: true
overview: 'Kanvas Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Microbiome, and Spatial Biology.


  Kanvas Biosciences'' developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.96
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kanvas-biosciences/kanvas-biosciences-2026-07-25T223453.png
security:
- kind: domain-security
  name: Kanvas Biosciences Domain Security
  slug: kanvas-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kanvas-biosciences
tags:
- Company
- Biotechnology
- Life Sciences
- Microbiome
- Spatial Biology
- Drug Discovery
- Immuno-Oncology
- Therapeutics
website: https://www.kanvasbio.com
---
