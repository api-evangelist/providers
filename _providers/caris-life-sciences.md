---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Caris Life Sciences Agentic Access
  operation_count: 3
  slug: caris-life-sciences-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://portal.caris.ai
  baseurl_source: declared
  description: Public informational pages for ordering and integration partners.
  name: Caris Life Sciences Information API
  slug: caris-life-sciences-information-api
- baseURL: https://portal.caris.ai
  baseurl_source: declared
  description: Browser-based Caris+Portal landing surface.
  name: Caris Life Sciences Portal API
  slug: caris-life-sciences-portal-api
artifact_total: 11
collections:
- collection_type: open
  name: Caris Life Sciences (Public Surface) Information API
  slug: open-caris-life-sciences-information-api
- collection_type: open
  name: Caris Life Sciences (Public Surface) Information Portal API
  slug: open-caris-life-sciences-portal-api
- collection_type: open
  name: Caris Life Sciences (Public Surface)
  slug: open-caris-life-sciences
common:
- group: company
  title: ''
  type: Blog
  url: https://www.carislifesciences.com/news-and-events/news/
- group: agent
  href: https://artifacts.apis.io/caris-life-sciences/agentic-access/caris-life-sciences-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/caris-life-sciences-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/caris-life-sciences/security/caris-life-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caris-life-sciences-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/caris-life-sciences
- group: company
  title: ''
  type: Website
  url: https://www.carislifesciences.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.carislifesciences.com/partners/ehr-integrations/
- group: commercial
  href: https://artifacts.apis.io/caris-life-sciences/plans/caris-life-sciences-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/caris-life-sciences-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/caris-life-sciences/rate-limits/caris-life-sciences-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/caris-life-sciences-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/caris-life-sciences/finops/caris-life-sciences-finops.yml
  title: ''
  type: FinOps
  url: finops/caris-life-sciences-finops.yml
created: '2026-06-20'
description: Caris Life Sciences is a molecular science and precision oncology company that delivers comprehensive tumor profiling (Caris Molecular Intelligence / MI Profiling) and a clinico-genomic real-world data platform (CODEai). Clinician access is through the Caris+Portal and partner-provisioned EHR integrations (Epic Orders and Results Anywhere, OncoEMR/Flatiron, iKnowMed, and other CMS-certified systems). Caris does not publish a public, self-serve developer API; integration is partner- and contract-based.
finops:
- has_sources: true
  method: generated
  name: Caris Life Sciences Finops
  primary_unit: ''
  service_category: Healthcare and Life Sciences
  slug: caris-life-sciences-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caris-life-sciences.png
layout: provider
modified: '2026-10-06'
name: Caris Life Sciences
nav: Providers
network: true
overview: 'Caris Life Sciences publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Information API and Portal API. Tagged areas include Precision Oncology, Molecular Profiling, Genomics, Healthcare, and EHR Integration.


  The Caris Life Sciences catalog on APIs.io includes 1 Spectral governance ruleset.


  Caris Life Sciences'' developer surface includes engineering blog, documentation, and 7 more developer resources.'
plans:
- name: Caris Life Sciences Plans Pricing
  plan_count: 2
  slug: caris-life-sciences-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Caris Life Sciences Rate Limits
  slug: caris-life-sciences-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Caris Life Sciences API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: caris-life-sciences-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 24.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 22.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/caris-life-sciences/caris-life-sciences-2026-06-20T174006.png
security:
- kind: domain-security
  name: Caris Life Sciences Domain Security
  slug: caris-life-sciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: caris-life-sciences
tags:
- Precision Oncology
- Molecular Profiling
- Genomics
- Healthcare
- EHR Integration
- Real-World Data
website: https://www.carislifesciences.com
---
