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
  name: National Science Foundation Agentic Access
  operation_count: 3
  slug: national-science-foundation-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.nsf.gov/services/v1/
  baseurl_source: declared
  description: The Awards API from National Science Foundation — 2 operation(s) for awards.
  name: National Science Foundation Awards API
  slug: national-science-foundation-awards-api
- baseURL: https://api.nsf.gov/services/v1/
  baseurl_source: declared
  description: The Awards.{format} API from National Science Foundation — 1 operation(s) for awards.{format}.
  name: National Science Foundation Awards.{format} API
  slug: national-science-foundation-awards-format-api
artifact_total: 11
collections:
- collection_type: open
  name: National Science Foundation Awards API
  slug: open-national-science-foundation-awards-api
- collection_type: open
  name: National Science Foundation Awards Awards.{format} API
  slug: open-national-science-foundation-awards-format-api
- collection_type: open
  name: National Science Foundation Awards API
  slug: open-national-science-foundation
common:
- group: design
  href: https://artifacts.apis.io/national-science-foundation/rules/national-science-foundation-rules.yml
  title: ''
  type: Spectral
  url: rules/national-science-foundation-rules.yml
- group: design
  href: https://artifacts.apis.io/national-science-foundation/vocabulary/national-science-foundation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/national-science-foundation-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/national-science-foundation/conformance/national-science-foundation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/national-science-foundation-conformance.yml
- group: other
  href: https://artifacts.apis.io/national-science-foundation/hosts/national-science-foundation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/national-science-foundation-hosts.yml
- group: build
  href: https://artifacts.apis.io/national-science-foundation/integrations/national-science-foundation-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/national-science-foundation-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/national-science-foundation/vendors/national-science-foundation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/national-science-foundation-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.nsf.gov/about/meetings/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nsf.gov/policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nsf.gov/news
- group: other
  title: ''
  type: Leadership
  url: https://www.nsf.gov/about/leadership
- group: commercial
  href: https://artifacts.apis.io/national-science-foundation/plans/national-science-foundation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-science-foundation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-science-foundation/rate-limits/national-science-foundation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-science-foundation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-science-foundation/finops/national-science-foundation-finops.yml
  title: ''
  type: FinOps
  url: finops/national-science-foundation-finops.yml
- group: other
  href: https://artifacts.apis.io/national-science-foundation/capabilities/national-science-foundation-capability-edges.yml
  title: National Science Foundation Business Capability Map
  type: CapabilityMap
  url: capabilities/national-science-foundation-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/national-science-foundation/agentic-access/national-science-foundation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/national-science-foundation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/national-science-foundation/security/national-science-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-science-foundation-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nsf-open
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-science-foundation
- group: company
  title: ''
  type: Website
  url: https://www.nsf.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nsf.gov/digital/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nsf.gov/funding/getting-started
- group: start
  title: ''
  type: Portal
  url: https://www.nsf.gov/developer
- group: company
  title: ''
  type: Blog
  url: https://www.nsf.gov/rss/rss_www_news.xml
coverage:
  checked: '2026-12-11'
  detail: NSF developer site provides API documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.nsf.gov/digital/developer
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-12-03'
description: The National Science Foundation (NSF) is an independent federal agency that supports fundamental research and education across a broad spectrum of non‑medical scientific and engineering disciplines. It funds groundbreaking research, advances knowledge, and fosters innovation through competitive grants, fellowships, and collaborative programs. NSF’s mission includes promoting STEM education, supporting infrastructure, and enabling discoveries that benefit society and the global scientific community.
finops:
- has_sources: false
  method: generated
  name: National Science Foundation Finops
  primary_unit: request
  service_category: API
  slug: national-science-foundation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-science-foundation.png
layout: provider
modified: '2026-05-19'
name: National Science Foundation
nav: Providers
network: true
overview: 'National Science Foundation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Awards API and Awards.{format} API. Tagged areas include Federal Government, Research, Science, Education, and Grants.


  The National Science Foundation catalog on APIs.io includes 1 Spectral governance ruleset.


  National Science Foundation''s developer surface includes support, documentation, getting-started guide, developer portal, engineering blog, and 18 more developer resources.'
plans:
- name: National Science Foundation Plans Pricing
  plan_count: 3
  slug: national-science-foundation-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: National Science Foundation Rate Limits
  slug: national-science-foundation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: National Science Foundation API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: national-science-foundation-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 18.4
      score: 11.7
      weight: 0.15
    base: 34.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.29
  coverage:
    artifact_dirs: 24
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 45.3
    developer_ergonomics: 44.2
    discoverability: 69.6
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.3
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
    regime: Education & Research
    regime_id: education
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/national-science-foundation/national-science-foundation-2026-06-20T190040.png
security:
- kind: domain-security
  name: National Science Foundation Domain Security
  slug: national-science-foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: national-science-foundation
tags:
- Federal Government
- Research
- Science
- Education
- Grants
- Innovation
website: https://www.nsf.gov/
---
