---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: RESTful bulk and transactional API for importing data, exporting results, running processes, and managing models within Anaplan workspaces.
  name: Anaplan Integration API v2.0
  slug: anaplan-integration-api-v20
- description: Manages authentication token creation and refresh for accessing all other Anaplan APIs using username/password or client certificate credentials.
  name: Anaplan Authentication Service API
  slug: anaplan-authentication-service-api
- description: Controls workflows, manages security, and supports retrieval, insertion, update, and deletion of financial data and metadata for consolidation use cases.
  name: Anaplan Financial Consolidation API
  slug: anaplan-financial-consolidation-api
- description: System for Cross-Domain Identity Management API for provisioning and managing user identities across multiple domains within the Anaplan platform.
  name: Anaplan SCIM API
  slug: anaplan-scim-api
- description: Enables creation of custom connections and integrations between Anaplan and external data sources and systems through CloudWorks.
  name: Anaplan CloudWorks API
  slug: anaplan-cloudworks-api
- description: Tracks and streams audit events and security alerts for integration with Security Information and Event Management (SIEM) services.
  name: Anaplan Audit API
  slug: anaplan-audit-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/anaplan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/anaplan/changelog/anaplan-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anaplan-changelog.yml
- group: design
  href: https://artifacts.apis.io/anaplan/json-ld/anaplan-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anaplan-context.jsonld
- group: auth
  title: ''
  type: Compliance
  url: https://trust.anaplan.com/
- group: agent
  href: https://artifacts.apis.io/anaplan/llms/anaplan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anaplan-llms.txt
- group: agent
  href: https://artifacts.apis.io/anaplan/well-known/anaplan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anaplan-well-known.yml
- group: other
  href: https://artifacts.apis.io/anaplan/hosts/anaplan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anaplan-hosts.yml
- group: build
  href: https://artifacts.apis.io/anaplan/integrations/anaplan-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anaplan-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anaplan/vendors/anaplan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anaplan-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anaplan.com/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://www.anaplan.com/platform/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anaplan.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.anaplan.com/news/
- group: start
  title: ''
  type: Login
  url: https://us1a.app.anaplan.com/auth/login
- group: other
  title: ''
  type: Leadership
  url: https://www.anaplan.com/about/leadership/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.anaplan.com/
- group: auth
  href: https://artifacts.apis.io/anaplan/security/anaplan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anaplan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anaplan/security/anaplan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anaplan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anaplan.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.anaplan.com
- group: docs
  title: ''
  type: APIReference
  url: https://help.anaplan.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anaplaninc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anaplan
- group: company
  title: ''
  type: Blog
  url: https://www.anaplan.com/blog/
- group: company
  href: https://artifacts.apis.io/anaplan/blogs/blogs.json
  title: ''
  type: BlogFeed
  url: blogs/blogs.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anaplan.com/platform/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.anaplan.com/
- group: other
  title: ''
  type: X
  url: https://x.com/anaplan
- group: commercial
  href: https://artifacts.apis.io/anaplan/plans/anaplan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anaplan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anaplan/rate-limits/anaplan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anaplan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anaplan/finops/anaplan-finops.yml
  title: ''
  type: FinOps
  url: finops/anaplan-finops.yml
- group: design
  href: https://artifacts.apis.io/anaplan/json-ld/anaplan-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/anaplan-context.jsonld
- group: other
  href: https://artifacts.apis.io/anaplan/compliance/anaplan-compliance.yml
  title: ''
  type: Attestations
  url: compliance/anaplan-compliance.yml
coverage:
  checked: '2026-12-06'
  detail: Anaplan's developer documentation is behind a login and served as a JavaScript‑rendered portal, so no public spec could be fetched.
  evidence:
  - status: 200
    url: https://help.anaplan.com
  reason: partner-login
  state: gated
created: '2026-06-12'
description: Anaplan is a cloud-native connected planning platform used by enterprises for financial planning and analysis (FP&A), supply chain planning, and sales performance management. Its REST API (Integration API v2.0) allows integrators to import and export data, trigger model processes, and manage Anaplan workspaces programmatically. Beyond bulk data operations, Anaplan exposes dedicated APIs for financial consolidation, identity management via SCIM, audit event streaming, application lifecycle management, and CloudWorks custom integrations. All API access requires authentication via the Anaplan Authentication Service API, which issues tokens using username/password credentials or client certificates.
finops:
- has_sources: false
  method: generated
  name: Anaplan Finops
  primary_unit: ''
  service_category: ''
  slug: anaplan-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anaplan.png
jsonld:
- class_count: 36
  name: Anaplan Context
  property_count: 2
  slug: anaplan-context
layout: provider
modified: '2026-06-12'
name: Anaplan
nav: Providers
network: true
overview: 'Anaplan is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Integration API v2.0, and 5 more. Tagged areas include Connected Planning, Enterprise Planning, FP&A, Supply Chain, and Sales Planning.


  The Anaplan catalog on APIs.io includes 1 JSON-LD context.


  Anaplan''s developer surface includes changelog, documentation, API reference, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Anaplan Plans Pricing
  plan_count: 3
  slug: anaplan-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Anaplan Rate Limits
  slug: anaplan-rate-limits
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 37.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 36.5
    discoverability: 82.1
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 39.3
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anaplan/anaplan-2026-06-20T171947.png
security:
- kind: domain-security
  name: Anaplan Domain Security
  slug: anaplan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Anaplan Trust Center
  slug: anaplan-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, CSA STAR
slug: anaplan
tags:
- Connected Planning
- Enterprise Planning
- FP&A
- Supply Chain
- Sales Planning
- Financial Consolidation
- SCIM
- REST
website: https://www.anaplan.com
---
