---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for searching scientific reagents, experimental data, literature, antibodies, and accelerating preclinical drug discovery workflows. Provides programmatic access to BenchSci's curated databas
  name: BenchSci API
  slug: benchsci-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/benchsci/security/benchsci-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/benchsci-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/benchsci/security/benchsci-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/benchsci-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/benchsci/security/benchsci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benchsci-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.benchsci.com
- group: docs
  title: ''
  type: Documentation
  url: https://knowledge.benchsci.com/home
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/benchsci
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/benchsci
- group: company
  title: ''
  type: Blog
  url: https://www.benchsci.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.benchsci.com/contact
- group: other
  title: ''
  type: X
  url: https://twitter.com/benchsci
- group: commercial
  href: https://artifacts.apis.io/benchsci/plans/benchsci-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/benchsci-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/benchsci/rate-limits/benchsci-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/benchsci-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/benchsci/finops/benchsci-finops.yml
  title: ''
  type: FinOps
  url: finops/benchsci-finops.yml
- group: other
  href: https://artifacts.apis.io/benchsci/compliance/benchsci-compliance.yml
  title: ''
  type: Attestations
  url: compliance/benchsci-compliance.yml
created: '2026-06-13'
description: BenchSci is an AI-powered biopharma R&D platform offering EMET, an integrated biology workbench for autonomous preclinical drug discovery. The platform provides access to 85M+ reagent and model system records (including 16M antibodies, 22M RNAi entries, and 18M CRISPR records), 38M+ scientific publications curated by PhD scientists, and an 858M-node knowledge graph. BenchSci enables scientists to search scientific reagents, experimental data, and literature through REST APIs and agentic workflows, accelerating target identification, experiment design, and lead optimization for biopharma research.
finops:
- has_sources: false
  method: generated
  name: BenchSci Finops
  primary_unit: ''
  service_category: ''
  slug: benchsci-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/benchsci.png
layout: provider
modified: '2026-06-13'
name: BenchSci
nav: Providers
network: true
overview: 'BenchSci is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biopharma, Drug Discovery, Artificial Intelligence, Reagents, and Antibodies.


  BenchSci''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: BenchSci Plans Pricing
  plan_count: 3
  slug: benchsci-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: BenchSci Rate Limits
  slug: benchsci-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 12.1
      score: 15.4
      weight: 0.15
    base: 21.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.83
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 21.8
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
screenshot: https://apis.io/screenshots/benchsci/benchsci-2026-06-20T173155.png
security:
- kind: domain-security
  name: BenchSci Domain Security
  slug: benchsci-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BenchSci Vulnerability Disclosure
  slug: benchsci-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: BenchSci Trust Center
  slug: benchsci-trust-center
  summary_line: SOC 2, GDPR
slug: benchsci
tags:
- Biopharma
- Drug Discovery
- Artificial Intelligence
- Reagents
- Antibodies
- Scientific Research
- Life Sciences
- Preclinical Research
website: https://www.benchsci.com
---
