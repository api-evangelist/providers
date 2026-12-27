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
    agent_skills: verified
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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Coursera Agentic Access
  operation_count: 5
  slug: coursera-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Public REST API for browsing Coursera's catalog of courses, specializations, instructors, partners, and categories. Verified live at api.coursera.org/api/courses.v1 with 21,000+ courses.
  name: Coursera Catalog API
  slug: catalog-api
- description: API for affiliate marketing partners to retrieve catalog data and tracking links.
  name: Coursera Affiliate API
  slug: affiliate-api
- baseURL: https://api.coursera.org
  baseurl_source: declared
  conformant_ops: 0
  description: Public catalog browsing
  name: Coursera Catalog API
  slug: coursera-catalog-api
- baseURL: https://www.coursera.org
  baseurl_source: declared
  description: The search-v1-controller API from Coursera — 1 operation(s) for search-v1-controller.
  name: Coursera Search V1 Controller API
  slug: coursera-search-v1-controller-api
artifact_total: 12
collections:
- collection_type: open
  name: Coursera Catalog API
  slug: open-coursera-catalog-api
- collection_type: open
  name: Coursera Catalog API
  slug: open-coursera
common:
- group: other
  href: https://artifacts.apis.io/coursera/capabilities/coursera-capability-edges.yml
  title: Coursera Business Capability Map
  type: CapabilityMap
  url: capabilities/coursera-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coursera/agentic-access/coursera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coursera-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coursera/security/coursera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coursera-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coursera
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coursera
- group: company
  title: ''
  type: Website
  url: https://www.coursera.org/
- group: other
  title: ''
  type: Developer
  url: https://building.coursera.org/
- group: commercial
  href: https://artifacts.apis.io/coursera/plans/coursera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coursera-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coursera/rate-limits/coursera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coursera-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coursera/finops/coursera-finops.yml
  title: ''
  type: FinOps
  url: finops/coursera-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.coursera.org/partners
- group: company
  title: ''
  type: Blog
  url: https://blog.coursera.org/feed/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coursera/skills
created: '2026-05-08'
description: Coursera is a global online learning platform offering courses, specializations, professional certificates, and degrees. The Catalog API provides public, read-only access to courses, instructors, partners, and categories; the Affiliate API supports partner programs.
finops:
- has_sources: true
  method: generated
  name: Coursera Finops
  primary_unit: ''
  service_category: Education & Training
  slug: coursera-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coursera.png
layout: provider
modified: '2026-05-08'
name: Coursera
nav: Providers
network: true
overview: 'Coursera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalog API, Search V1 Controller API, and 2 more. Tagged areas include EdTech, E-Learning, Catalog, and MOOC.


  The Coursera catalog on APIs.io includes 1 Spectral governance ruleset.


  Coursera''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Coursera Plans Pricing
  plan_count: 2
  slug: coursera-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Coursera Rate Limits
  slug: coursera-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Coursera API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: coursera-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 25.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.5
    catalog_earned_first_party: 0.0
    catalog_gap: 79.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 49.3
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/coursera/coursera-2026-06-20T175124.png
security:
- kind: domain-security
  name: Coursera Domain Security
  slug: coursera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coursera
tags:
- EdTech
- E-Learning
- Catalog
- MOOC
website: https://www.coursera.org/
---
