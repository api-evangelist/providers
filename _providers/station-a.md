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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 126
  human_in_the_loop: 4
  name: Station A Agentic Access
  operation_count: 236
  slug: station-a-agentic-access
  summary_line: 236 operations · 126 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The account API from Station A, for account.
  name: Station A Account API
  slug: station-a-account-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The admin API from Station A, for admin.
  name: Station A Admin API
  slug: station-a-admin-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The auth API from Station A, for auth.
  name: Station A Auth API
  slug: station-a-auth-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The content API from Station A, for content.
  name: Station A Content API
  slug: station-a-content-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The export API from Station A, for export.
  name: Station A Export API
  slug: station-a-export-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The link API from Station A, for link.
  name: Station A Link API
  slug: station-a-link-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The maps API from Station A, for maps.
  name: Station A Maps API
  slug: station-a-maps-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The marketplace API from Station A, for marketplace.
  name: Station A Marketplace API
  slug: station-a-marketplace-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The meta API from Station A, for meta.
  name: Station A Meta API
  slug: station-a-meta-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The organization API from Station A, for organization.
  name: Station A Organization API
  slug: station-a-organization-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The portfolio API from Station A, for portfolio.
  name: Station A Portfolio API
  slug: station-a-portfolio-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The portfolio review API from Station A, for portfolio review.
  name: Station A portfolio review API
  slug: station-a-portfolio-review-api
- baseURL: https://api.stationa.com
  baseurl_source: declared
  description: The Projects API from Station A, for projects.
  name: Station A Projects API
  slug: station-a-projects-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/station-a/agentic-access/station-a-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/station-a-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/station-a/rules/station-a-rules.yml
  title: ''
  type: Spectral
  url: rules/station-a-rules.yml
- group: design
  href: https://artifacts.apis.io/station-a/json-ld/station-a-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/station-a-context.jsonld
- group: design
  href: https://artifacts.apis.io/station-a/vocabulary/station-a-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/station-a-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/station-a/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/station-a/data-model/station-a-data-model.yml
  title: ''
  type: DataModel
  url: data-model/station-a-data-model.yml
- group: auth
  href: https://artifacts.apis.io/station-a/security/station-a-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/station-a-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/station-a/errors/station-a-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/station-a-problem-types.yml
- group: design
  href: https://artifacts.apis.io/station-a/conformance/station-a-conformance.yml
  title: ''
  type: Conformance
  url: conformance/station-a-conformance.yml
- group: auth
  href: https://artifacts.apis.io/station-a/well-known/station-a-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/station-a-security.txt
- group: agent
  href: https://artifacts.apis.io/station-a/well-known/station-a-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/station-a-well-known.yml
- group: other
  href: https://artifacts.apis.io/station-a/hosts/station-a-hosts.yml
  title: ''
  type: Hosts
  url: hosts/station-a-hosts.yml
- group: other
  href: https://artifacts.apis.io/station-a/vendors/station-a-vendors.yml
  title: ''
  type: Vendors
  url: vendors/station-a-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stationa.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.stationa.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stationa.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stationa.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://stationa.com/pricing
- group: start
  title: ''
  type: Login
  url: https://org.stationa.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jerluc
- group: company
  title: ''
  type: Blog
  url: https://blog.stationa.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.stationa.com/
- group: auth
  href: https://artifacts.apis.io/station-a/security/station-a-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/station-a-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/station-a/security/station-a-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/station-a-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stationa.com/
created: '2026-12-18'
description: Station A connects real estate owners and tenants with battery storage solutions to capture lucrative energy opportunities, accelerate clean power projects, and generate lease income while reducing carbon footprints. The platform simplifies energy management, amplifies value for property portfolios, and offers a fast path to clean megawatt capacity.
image: https://cdn.prod.website-files.com/66a8100406c547a48ae51981/6acea6b1adf8d0f7aa0315a9_stationa-platform.jpg
json_schemas:
- name: AllCashMetricsSummary
  property_count: 24
  slug: station-a-all-cash-metrics-summary
- name: Parcel
  property_count: 26
  slug: station-a-parcel
- name: ProjectResponseForBuyer
  property_count: 22
  slug: station-a-project-response-for-buyer
- name: ProviderProfile
  property_count: 35
  slug: station-a-provider-profile
- name: ProviderResponse
  property_count: 41
  slug: station-a-provider-response
- name: Provider
  property_count: 39
  slug: station-a-provider
jsonld:
- class_count: 120
  name: Station A Context
  property_count: 330
  slug: station-a-context
layout: provider
modified: '2026-12-18'
name: Station A
nav: Providers
network: true
overview: 'Station A publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Admin API, Auth API, and 10 more. Tagged areas include Energy, Real Estate, Battery Storage, Clean Power, and Platform.


  The Station A catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Station A''s developer surface includes support, pricing, engineering blog, documentation, and 21 more developer resources.'
plans:
- name: Station A Plans Pricing
  plan_count: 0
  slug: station-a-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Station A API Rules
  rule_count: 40
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 9
  slug: station-a-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 13.2
      score: 22.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 39.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.36
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 58.4
    developer_ergonomics: 18.0
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: domain-security
  name: Station A Domain Security
  slug: station-a-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Station A Vulnerability Disclosure
  slug: station-a-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: station-a-project-management
  slug: station-a-project-management
  url: https://artifacts.apis.io/station-a/skills/station-a-project-management.md
slug: station-a
tags:
- Energy
- Real Estate
- Battery Storage
- Clean Power
- Platform
- Company
website: https://stationa.com/
---
