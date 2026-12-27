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
  href: https://artifacts.apis.io/oncimmune/security/oncimmune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oncimmune-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oncimmune.com/
- group: operate
  title: ''
  type: Support
  url: https://www.oncimmune.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oncimmune.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oncimmune.com/terms-of-use/
- group: other
  href: https://artifacts.apis.io/oncimmune/privacy/oncimmune-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oncimmune-privacy-policy.yml
created: '2026-07-17'
description: Oncimmune is a biotechnology company specializing in antibody and autoantibody biomarker discovery for precision medicine. Its proprietary ImmunoINSIGHTS platform screens against 9,000+ human antigens using Luminex xMAP bead-based multiplexed immunoassay technology, minimal sample volumes, high-throughput automated robotic workflows, and proprietary machine-learning algorithms to identify immune-system signatures across immuno-oncology, autoimmune disease, and infectious disease. Products include the ImmunoINSIGHTS 2K targeted panels, custom biomarker discovery services, and bioinformatics/data-science multiomics integration. Oncimmune was acquired by Alden Scientific in July 2025. The company operates as a research and discovery services provider and does not publish a public developer or API platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oncimmune.png
layout: provider
modified: '2026-07-20'
name: Oncimmune
nav: Providers
network: true
overview: 'Oncimmune is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Precision Medicine, Biomarker Discovery, and Immuno-Oncology.


  Oncimmune''s developer surface includes support and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.23
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oncimmune/oncimmune-2026-08-07T190220.png
security:
- kind: domain-security
  name: Oncimmune Domain Security
  slug: oncimmune-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oncimmune
tags:
- Company
- Biotechnology
- Precision Medicine
- Biomarker Discovery
- Immuno-Oncology
- Autoantibody
- Diagnostics
- Life Sciences
website: https://www.oncimmune.com/
---
