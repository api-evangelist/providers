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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    pagination_ratio: partial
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
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Uptime.com Agentic Access
  operation_count: 39
  slug: uptime-com-agentic-access
  summary_line: 39 operations · 22 acting
api_count: 1
apis:
- baseURL: https://uptime.com/api/v1
  baseurl_source: declared
  description: Create, list, update, pause, resume, and delete monitoring checks.
  name: Uptime.com Checks API
  slug: uptime-com-checks-api
- baseURL: https://uptime.com/api/v1
  baseurl_source: declared
  description: Manage contact groups used for alert notifications.
  name: Uptime.com Contacts API
  slug: uptime-com-contacts-api
- baseURL: https://uptime.com/api/v1
  baseurl_source: declared
  description: Manage notification integrations.
  name: Uptime.com Integrations API
  slug: uptime-com-integrations-api
- baseURL: https://uptime.com/api/v1
  baseurl_source: declared
  description: List and retrieve detected outage records.
  name: Uptime.com Outages API
  slug: uptime-com-outages-api
- baseURL: https://uptime.com/api/v1
  baseurl_source: declared
  description: Create, list, update, and delete SLA reports.
  name: Uptime.com SLA Reports API
  slug: uptime-com-sla-reports-api
- baseURL: https://uptime.com/api/v1
  baseurl_source: declared
  description: Manage status pages, components, and incidents.
  name: Uptime.com Status Pages API
  slug: uptime-com-status-pages-api
- baseURL: https://uptime.com/api/v1
  baseurl_source: declared
  description: Manage color-coded check tags.
  name: Uptime.com Tags API
  slug: uptime-com-tags-api
artifact_total: 22
collections:
- collection_type: open
  name: Uptime.com REST Checks API
  slug: open-uptime-com-checks-api
- collection_type: open
  name: Uptime.com REST Checks Contacts API
  slug: open-uptime-com-contacts-api
- collection_type: open
  name: Uptime.com REST Checks Integrations API
  slug: open-uptime-com-integrations-api
- collection_type: open
  name: Uptime.com REST Checks Outages API
  slug: open-uptime-com-outages-api
- collection_type: open
  name: Uptime.com REST Checks SLA Reports API
  slug: open-uptime-com-sla-reports-api
- collection_type: open
  name: Uptime.com REST Checks Status Pages API
  slug: open-uptime-com-status-pages-api
- collection_type: open
  name: Uptime.com REST Checks Tags API
  slug: open-uptime-com-tags-api
- collection_type: open
  name: Uptime.com REST API
  slug: open-uptime-com
common:
- group: other
  href: https://artifacts.apis.io/uptime-com/capabilities/uptime-com-capability-edges.yml
  title: Uptime.com Business Capability Map
  type: CapabilityMap
  url: capabilities/uptime-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/uptime-com/vendor-facets/uptime-com-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/uptime-com-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/uptime-com/agentic-access/uptime-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uptime-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uptime-com/security/uptime-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uptime-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uptime-com/authentication/uptime-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uptime-com-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uptime-com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uptime-com
- group: company
  title: ''
  type: Website
  url: https://uptime.com/
- group: docs
  title: ''
  type: Documentation
  url: https://uptime.com/api/v1/docs/
- group: commercial
  href: https://artifacts.apis.io/uptime-com/plans/uptime-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uptime-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uptime-com/rate-limits/uptime-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uptime-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uptime-com/finops/uptime-com-finops.yml
  title: ''
  type: FinOps
  url: finops/uptime-com-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://uptime.com/blog/feed/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uptime-com/uptime-skills
created: '2026-06-21'
description: Uptime.com is a website, application, and infrastructure monitoring platform providing uptime checks, transaction and API monitoring, page speed checks, SLA reporting, status pages, and alerting from a global network of probe servers. Its REST API at https://uptime.com/api/v1 (Token authentication) lets customers programmatically manage checks, outages, SLA reports, status pages, contacts, integrations, and tags.
finops:
- has_sources: true
  method: generated
  name: Uptime.com Finops
  primary_unit: ''
  service_category: Monitoring and Observability
  slug: uptime-com-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uptime-com.png
layout: provider
modified: '2026-06-21'
name: Uptime.com
nav: Providers
network: true
overview: 'Uptime.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Checks API, Contacts API, Integrations API, and 4 more. Tagged areas include Monitoring, Uptime, Website Monitoring, Status Pages, and SLA.


  The Uptime.com catalog on APIs.io includes 1 Spectral governance ruleset.


  Uptime.com''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Uptime.com Plans Pricing
  plan_count: 4
  slug: uptime-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Uptime.com Rate Limits
  slug: uptime-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Uptime.com API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: uptime-com-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.86
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uptime-com/uptime-com-2026-09-02T165134.png
security:
- kind: authentication
  name: Uptime.com Authentication
  slug: uptime-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Uptime.com Domain Security
  slug: uptime-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uptime-com
tags:
- Monitoring
- Uptime
- Website Monitoring
- Status Pages
- SLA
website: https://uptime.com/
---
