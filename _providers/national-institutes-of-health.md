---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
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
  score: 17.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: National Institutes of Health Agentic Access
  operation_count: 2
  slug: national-institutes-of-health-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.reporter.nih.gov
  baseurl_source: declared
  description: The Projects API from National Institutes of Health — 1 operation(s) for projects.
  name: National Institutes of Health Projects API
  slug: national-institutes-of-health-projects-api
- baseURL: https://api.reporter.nih.gov
  baseurl_source: declared
  description: The Publications API from National Institutes of Health — 1 operation(s) for publications.
  name: National Institutes of Health Publications API
  slug: national-institutes-of-health-publications-api
artifact_total: 11
collections:
- collection_type: open
  name: NIH RePORTER Projects API
  slug: open-national-institutes-of-health-projects-api
- collection_type: open
  name: NIH RePORTER Projects Publications API
  slug: open-national-institutes-of-health-publications-api
- collection_type: open
  name: NIH RePORTER API
  slug: open-national-institutes-of-health
common:
- group: design
  href: https://artifacts.apis.io/national-institutes-of-health/rules/national-institutes-of-health-rules.yml
  title: ''
  type: Spectral
  url: rules/national-institutes-of-health-rules.yml
- group: design
  href: https://artifacts.apis.io/national-institutes-of-health/vocabulary/national-institutes-of-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/national-institutes-of-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/national-institutes-of-health/conformance/national-institutes-of-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/national-institutes-of-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/national-institutes-of-health/hosts/national-institutes-of-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/national-institutes-of-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/national-institutes-of-health/integrations/national-institutes-of-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/national-institutes-of-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/national-institutes-of-health/vendors/national-institutes-of-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/national-institutes-of-health-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nih.gov/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nih.gov/news-and-media/news
- group: commercial
  href: https://artifacts.apis.io/national-institutes-of-health/plans/national-institutes-of-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-institutes-of-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-institutes-of-health/rate-limits/national-institutes-of-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-institutes-of-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-institutes-of-health/finops/national-institutes-of-health-finops.yml
  title: ''
  type: FinOps
  url: finops/national-institutes-of-health-finops.yml
- group: other
  href: https://artifacts.apis.io/national-institutes-of-health/capabilities/national-institutes-of-health-capability-edges.yml
  title: National Institutes of Health Business Capability Map
  type: X-CapabilityMap
  url: capabilities/national-institutes-of-health-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/national-institutes-of-health/agentic-access/national-institutes-of-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/national-institutes-of-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/national-institutes-of-health/security/national-institutes-of-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-institutes-of-health-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NIHGOV
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-institutes-of-health
- group: company
  title: ''
  type: Website
  url: https://www.nih.gov/
- group: start
  title: ''
  type: Portal
  url: https://api.reporter.nih.gov/
coverage:
  checked: '2026-12-22'
  detail: Swagger UI at api.reporter.nih.gov loads specs via JavaScript, but no OpenAPI document is directly fetchable.
  evidence:
  - status: 200
    url: https://api.reporter.nih.gov/
  reason: js-rendered-docs
  state: unreadable
created: '2024-12-03'
description: The National Institutes of Health (NIH) is the United States' premier medical research agency, operating under the U.S. Department of Health and Human Services. It funds and conducts a broad spectrum of biomedical research to enhance health, prevent disease, and extend life. NIH provides public data services such as the RePORTER API, which offers programmatic access to detailed information on NIH‑funded research projects, associated publications, funding amounts, investigators, and institutions. These APIs enable developers, researchers, and policymakers to explore and analyze the impact of federal research investments across a wide range of scientific domains.
finops:
- has_sources: false
  method: generated
  name: National Institutes of Health Finops
  primary_unit: request
  service_category: API
  slug: national-institutes-of-health-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-institutes-of-health.png
layout: provider
modified: '2026-05-19'
name: National Institutes of Health
nav: Providers
network: true
overview: 'National Institutes of Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Projects API and Publications API. Tagged areas include Federal Government, Health, Research, Funding, and Publications.


  The National Institutes of Health catalog on APIs.io includes 1 Spectral governance ruleset.


  National Institutes of Health''s developer surface includes developer portal and 17 more developer resources.'
plans:
- name: National Institutes of Health Plans Pricing
  plan_count: 3
  slug: national-institutes-of-health-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: National Institutes of Health Rate Limits
  slug: national-institutes-of-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: National Institutes of Health API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: national-institutes-of-health-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 12.1
      score: 10.3
      weight: 0.15
    base: 29.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.23
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.9
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 47.3
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/national-institutes-of-health/national-institutes-of-health-2026-06-20T190030.png
security:
- kind: domain-security
  name: National Institutes of Health Domain Security
  slug: national-institutes-of-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: national-institutes-of-health
tags:
- Federal Government
- Health
- Research
- Funding
- Publications
website: https://www.nih.gov/
---
