---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    pagination_ratio: paginated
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: ProductPlan Agentic Access
  operation_count: 64
  slug: productplan-agentic-access
  summary_line: 64 operations · 32 acting
api_count: 1
apis:
- baseURL: https://app.productplan.com
  baseurl_source: declared
  description: Manage bars (features/items) within roadmaps
  name: ProductPlan Bars API
  slug: productplan-bars-api
- baseURL: https://app.productplan.com
  baseurl_source: declared
  description: Manage ideas, opportunities, customers, and idea forms
  name: ProductPlan Discovery API
  slug: productplan-discovery-api
- baseURL: https://app.productplan.com
  baseurl_source: declared
  description: Manage launches, checklist sections, and tasks
  name: ProductPlan Launches API
  slug: productplan-launches-api
- baseURL: https://app.productplan.com
  baseurl_source: declared
  description: Manage roadmaps, lanes, milestones, bars, and comments
  name: ProductPlan Roadmaps API
  slug: productplan-roadmaps-api
- baseURL: https://app.productplan.com
  baseurl_source: declared
  conformant_ops: 0
  description: Application status
  name: ProductPlan Status API
  slug: productplan-status-api
- baseURL: https://app.productplan.com
  baseurl_source: declared
  description: Manage OKR objectives and key results
  name: ProductPlan Strategy API
  slug: productplan-strategy-api
- baseURL: https://app.productplan.com
  baseurl_source: declared
  description: List teams
  name: ProductPlan Teams API
  slug: productplan-teams-api
- baseURL: https://app.productplan.com
  baseurl_source: declared
  description: List account users
  name: ProductPlan Users API
  slug: productplan-users-api
artifact_total: 38
collections:
- collection_type: open
  name: ProductPlan REST Bars API
  slug: open-productplan-bars-api
- collection_type: open
  name: ProductPlan REST Bars Discovery API
  slug: open-productplan-discovery-api
- collection_type: open
  name: ProductPlan REST Bars Launches API
  slug: open-productplan-launches-api
- collection_type: open
  name: ProductPlan REST Bars Roadmaps API
  slug: open-productplan-roadmaps-api
- collection_type: open
  name: ProductPlan REST Bars Status API
  slug: open-productplan-status-api
- collection_type: open
  name: ProductPlan REST Bars Strategy API
  slug: open-productplan-strategy-api
- collection_type: open
  name: ProductPlan REST Bars Teams API
  slug: open-productplan-teams-api
- collection_type: open
  name: ProductPlan REST Bars Users API
  slug: open-productplan-users-api
common:
- group: other
  href: https://artifacts.apis.io/productplan/capabilities/productplan-capability-edges.yml
  title: ProductPlan Business Capability Map
  type: CapabilityMap
  url: capabilities/productplan-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/productplan/agentic-access/productplan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/productplan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/productplan/security/productplan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/productplan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/productplan/security/productplan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/productplan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/productplan/security/productplan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/productplan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/productplan/authentication/productplan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/productplan-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.productplan.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.productplan.com/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ProductPlan
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/productplan
- group: company
  title: ''
  type: Blog
  url: https://www.productplan.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.productplan.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.productplan.com
- group: other
  title: ''
  type: X
  url: https://x.com/ProductPlan
- group: commercial
  href: https://artifacts.apis.io/productplan/plans/productplan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/productplan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/productplan/rate-limits/productplan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/productplan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/productplan/finops/productplan-finops.yml
  title: ''
  type: FinOps
  url: finops/productplan-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.productplan.com/integrations
- group: other
  href: https://artifacts.apis.io/productplan/compliance/productplan-compliance.yml
  title: ''
  type: Attestations
  url: compliance/productplan-compliance.yml
created: '2026-06-13'
description: ProductPlan is a road mapping software platform providing a REST API for creating and managing roadmaps, features, goals, OKRs, launches, and discovery. It integrates with tools like Jira, GitHub, Slack, and Trello, enabling teams to plan, align, and share product strategies with stakeholders.
examples:
- key_count: 12
  name: Bar Create
  slug: bar-create
- key_count: 1
  name: Bar Response
  slug: bar-response
- key_count: 3
  name: Idea Create
  slug: idea-create
- key_count: 1
  name: Key Result Update
  slug: key-result-update
- key_count: 2
  name: Objective Create
  slug: objective-create
- key_count: 2
  name: Roadmap List Response
  slug: roadmap-list-response
finops:
- has_sources: false
  method: generated
  name: ProductPlan Finops
  primary_unit: ''
  service_category: ''
  slug: productplan-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/productplan.png
json_schemas:
- name: Bar
  property_count: 19
  slug: bar
- name: Idea
  property_count: 6
  slug: idea
- name: KeyResult
  property_count: 7
  slug: key-result
- name: Launch
  property_count: 6
  slug: launch
- name: Objective
  property_count: 5
  slug: objective
- name: Roadmap
  property_count: 5
  slug: roadmap
jsonld:
- class_count: 46
  name: Productplan Context
  property_count: 16
  slug: productplan-context
layout: provider
modified: '2026-06-13'
name: ProductPlan
nav: Providers
network: true
overview: 'ProductPlan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bars API, Discovery API, Launches API, and 5 more. Tagged areas include Roadmapping, Product Management, OKRs, Roadmaps, and Features.


  The ProductPlan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ProductPlan''s developer surface includes authentication, documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: ProductPlan Plans Pricing
  plan_count: 1
  slug: productplan-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: ProductPlan Rate Limits
  slug: productplan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ProductPlan — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: productplan-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.22
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 9.8
    contract_quality: 63.8
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/productplan/productplan-2026-06-20T192137.png
security:
- kind: authentication
  name: ProductPlan Authentication
  slug: productplan-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ProductPlan Domain Security
  slug: productplan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ProductPlan Vulnerability Disclosure
  slug: productplan-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ProductPlan Trust Center
  slug: productplan-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: productplan
tags:
- Roadmapping
- Product Management
- OKRs
- Roadmaps
- Features
- Product Strategy
- Launches
- Discovery
- Integration
website: https://www.productplan.com
---
