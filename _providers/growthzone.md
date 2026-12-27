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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: GrowthZone Agentic Access
  operation_count: 25
  slug: growthzone-agentic-access
  summary_line: 25 operations · 5 acting
api_count: 1
apis:
- baseURL: https://{subdomain}.growthzoneapp.com/api
  baseurl_source: declared
  description: Certification tracks and component completion.
  name: GrowthZone Certifications API
  slug: growthzone-certifications-api
- baseURL: https://{subdomain}.growthzoneapp.com/api
  baseurl_source: declared
  description: Individuals (persons) and organizations, and their related data.
  name: GrowthZone Contacts API
  slug: growthzone-contacts-api
- baseURL: https://{subdomain}.growthzoneapp.com/api
  baseurl_source: declared
  description: Association event calendar and registration (modeled).
  name: GrowthZone Events API
  slug: growthzone-events-api
- baseURL: https://{subdomain}.growthzoneapp.com/api
  baseurl_source: declared
  description: Groups, categories, and directory listings.
  name: GrowthZone Groups & Directory API
  slug: growthzone-groups-directory-api
- baseURL: https://{subdomain}.growthzoneapp.com/api
  baseurl_source: declared
  description: Membership types and member rosters.
  name: GrowthZone Memberships API
  slug: growthzone-memberships-api
- baseURL: https://{subdomain}.growthzoneapp.com/api
  baseurl_source: declared
  description: Recurring membership billing runs by membership type.
  name: GrowthZone Scheduled Billing API
  slug: growthzone-scheduled-billing-api
artifact_total: 20
collections:
- collection_type: open
  name: GrowthZone REST Certifications API
  slug: open-growthzone-certifications-api
- collection_type: open
  name: GrowthZone REST Certifications Contacts API
  slug: open-growthzone-contacts-api
- collection_type: open
  name: GrowthZone REST Certifications Events API
  slug: open-growthzone-events-api
- collection_type: open
  name: GrowthZone REST Certifications Groups & Directory API
  slug: open-growthzone-groups-directory-api
- collection_type: open
  name: GrowthZone REST Certifications Memberships API
  slug: open-growthzone-memberships-api
- collection_type: open
  name: GrowthZone REST Certifications Scheduled Billing API
  slug: open-growthzone-scheduled-billing-api
- collection_type: open
  name: GrowthZone REST API
  slug: open-growthzone
common:
- group: company
  title: ''
  type: Blog
  url: https://www.growthzone.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.growthzone.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/growthzone/capabilities/growthzone-capability-edges.yml
  title: GrowthZone Business Capability Map
  type: CapabilityMap
  url: capabilities/growthzone-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/growthzone/agentic-access/growthzone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/growthzone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/growthzone/security/growthzone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growthzone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/growthzone/authentication/growthzone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/growthzone-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/growthzone
- group: company
  title: ''
  type: Website
  url: https://www.growthzone.com
- group: docs
  title: ''
  type: Documentation
  url: https://integration.growthzone.com
- group: commercial
  href: https://artifacts.apis.io/growthzone/plans/growthzone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/growthzone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/growthzone/rate-limits/growthzone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/growthzone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/growthzone/finops/growthzone-finops.yml
  title: ''
  type: FinOps
  url: finops/growthzone-finops.yml
created: '2026-07-05'
description: GrowthZone is association management software (AMS) for chambers of commerce, trade and professional associations, and member-based organizations - covering membership management, member and organization contacts, event registration, invoicing and scheduled billing, member directories, certifications, and communications. The GrowthZone REST API (base https://{subdomain}.growthzoneapp.com/api) exposes this data programmatically for CMS/directory embeds, SSO, and mobile integrations. It is a partner/customer-gated API - access requires an account with API Access enabled and an API Key issued by GrowthZone WebSupport - and is documented publicly at integration.growthzone.com. GrowthZone also operates ChamberMaster and MemberZone, which expose a separate legacy REST API. OAuth 2.0 / OpenID Connect is supported for SSO.
finops:
- has_sources: true
  method: generated
  name: GrowthZone Finops
  primary_unit: ''
  service_category: Business Applications
  slug: growthzone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/growthzone.png
layout: provider
modified: '2026-10-06'
name: GrowthZone
nav: Providers
network: true
overview: 'GrowthZone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Certifications API, Contacts API, Events API, and 3 more. Tagged areas include Association Management, AMS, Membership Management, Chambers of Commerce, and Chamber Master.


  The GrowthZone catalog on APIs.io includes 1 Spectral governance ruleset.


  GrowthZone''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: GrowthZone Plans Pricing
  plan_count: 3
  slug: growthzone-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: GrowthZone Rate Limits
  slug: growthzone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: GrowthZone API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: growthzone-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.82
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
    contract_quality: 43.6
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 25.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/growthzone/growthzone-2026-07-25T220401.png
security:
- kind: authentication
  name: GrowthZone Authentication
  slug: growthzone-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: GrowthZone Domain Security
  slug: growthzone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: growthzone
tags:
- Association Management
- AMS
- Membership Management
- Chambers of Commerce
- Chamber Master
- Member Directory
- Event
- Billing
website: https://www.growthzone.com
---
