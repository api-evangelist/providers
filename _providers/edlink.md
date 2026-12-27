---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Edlink Agentic Access
  operation_count: 22
  slug: edlink-agentic-access
  summary_line: 22 operations · 1 acting
api_count: 1
apis:
- baseURL: https://ed.link/api/v2
  baseurl_source: declared
  description: Institution-level roster and school data.
  name: Edlink Graph API
  slug: edlink-graph-api
- baseURL: https://ed.link/api/v2
  baseurl_source: declared
  description: Source and integration metadata.
  name: Edlink Integrations API
  slug: edlink-integrations-api
- baseURL: https://ed.link/api/v2
  baseurl_source: declared
  description: OAuth 2.0 and OpenID Connect single sign-on.
  name: Edlink SSO API
  slug: edlink-sso-api
artifact_total: 23
collections:
- collection_type: open
  name: Edlink Agents API
  slug: open-edlink-agents-api
- collection_type: open
  name: Edlink Agents Classes API
  slug: open-edlink-classes-api
- collection_type: open
  name: Edlink Agents Courses API
  slug: open-edlink-courses-api
- collection_type: open
  name: Edlink Agents Districts API
  slug: open-edlink-districts-api
- collection_type: open
  name: Edlink Agents Enrollments API
  slug: open-edlink-enrollments-api
- collection_type: open
  name: Edlink Agents Events API
  slug: open-edlink-events-api
- collection_type: open
  name: Edlink Agents Graph API
  slug: open-edlink-graph-api
- collection_type: open
  name: Edlink Agents Integrations API
  slug: open-edlink-integrations-api
- collection_type: open
  name: Edlink Agents People API
  slug: open-edlink-people-api
- collection_type: open
  name: Edlink Agents Schools API
  slug: open-edlink-schools-api
- collection_type: open
  name: Edlink Agents Sections API
  slug: open-edlink-sections-api
- collection_type: open
  name: Edlink Agents SSO API
  slug: open-edlink-sso-api
- collection_type: open
  name: Edlink API
  slug: open-edlink
common:
- group: other
  href: https://artifacts.apis.io/edlink/capabilities/edlink-capability-edges.yml
  title: Edlink Business Capability Map
  type: CapabilityMap
  url: capabilities/edlink-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/edlink/agentic-access/edlink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edlink-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/edlink/security/edlink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edlink-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/edlink/authentication/edlink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edlink-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://ed.link/community/rss/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edlink
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/edlink-inc
- group: company
  title: ''
  type: Website
  url: https://ed.link/
- group: docs
  title: ''
  type: Documentation
  url: https://ed.link/docs
- group: commercial
  href: https://artifacts.apis.io/edlink/plans/edlink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edlink-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/edlink/rate-limits/edlink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/edlink-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/edlink/finops/edlink-finops.yml
  title: ''
  type: FinOps
  url: finops/edlink-finops.yml
created: '2026-06-21'
description: Edlink is an education-integration platform offering a unified API for rostering and school data across SIS and LMS systems. The Edlink Graph API exposes normalized districts, schools, classes, sections, courses, people, and enrollments from hundreds of source systems behind a single Bearer-authenticated REST interface, plus SSO, source integrations, and change events.
finops:
- has_sources: true
  method: generated
  name: Edlink Finops
  primary_unit: ''
  service_category: Education Integration
  slug: edlink-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/edlink.png
layout: provider
modified: '2026-06-21'
name: Edlink
nav: Providers
network: true
overview: 'Edlink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Graph API, Integrations API, and SSO API. Tagged areas include Education, EdTech, Rostering, SIS, and LMS.


  The Edlink catalog on APIs.io includes 1 Spectral governance ruleset.


  Edlink''s developer surface includes authentication, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Edlink Plans Pricing
  plan_count: 3
  slug: edlink-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: Edlink Rate Limits
  slug: edlink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Edlink API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 1
  slug: edlink-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 18.4
      score: 11.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.71
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.6
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/edlink/edlink-2026-07-25T212853.png
security:
- kind: authentication
  name: Edlink Authentication
  slug: edlink-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Edlink Domain Security
  slug: edlink-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: edlink
tags:
- Education
- EdTech
- Rostering
- SIS
- LMS
- Integration
- Unified API
website: https://ed.link/
---
