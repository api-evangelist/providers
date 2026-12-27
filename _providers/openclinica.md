---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    openapi_examples: verified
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: OpenClinica Agentic Access
  operation_count: 14
  slug: openclinica-agentic-access
  summary_line: 14 operations · 9 acting
api_count: 1
apis:
- baseURL: https://{subdomain}.build.openclinica.io/user-service/api
  baseurl_source: declared
  description: OAuth 2.0 token acquisition.
  name: OpenClinica Authentication API
  slug: openclinica-authentication-api
- baseURL: https://{subdomain}.build.openclinica.io/user-service/api
  baseurl_source: declared
  description: Bulk participant and event operations plus the bulk actions log.
  name: OpenClinica Bulk Operations API
  slug: openclinica-bulk-operations-api
- baseURL: https://{subdomain}.build.openclinica.io/user-service/api
  baseurl_source: declared
  description: Import and retrieve CRF data using CDISC ODM.
  name: OpenClinica Clinical Data API
  slug: openclinica-clinical-data-api
- baseURL: https://{subdomain}.build.openclinica.io/user-service/api
  baseurl_source: declared
  description: Read ODM study design metadata.
  name: OpenClinica Metadata API
  slug: openclinica-metadata-api
- baseURL: https://{subdomain}.build.openclinica.io/user-service/api
  baseurl_source: declared
  description: Study participants (subjects) - add, update, list, and extract contact info.
  name: OpenClinica Participants API
  slug: openclinica-participants-api
- baseURL: https://{subdomain}.build.openclinica.io/user-service/api
  baseurl_source: declared
  description: Scheduling and updating study events (visits) for participants.
  name: OpenClinica Study Events API
  slug: openclinica-study-events-api
artifact_total: 21
collections:
- collection_type: open
  name: OpenClinica REST Authentication API
  slug: open-openclinica-authentication-api
- collection_type: open
  name: OpenClinica REST Authentication Bulk Operations API
  slug: open-openclinica-bulk-operations-api
- collection_type: open
  name: OpenClinica REST Authentication Clinical Data API
  slug: open-openclinica-clinical-data-api
- collection_type: open
  name: OpenClinica REST Authentication Metadata API
  slug: open-openclinica-metadata-api
- collection_type: open
  name: OpenClinica REST Authentication Participants API
  slug: open-openclinica-participants-api
- collection_type: open
  name: OpenClinica REST Authentication Study Events API
  slug: open-openclinica-study-events-api
- collection_type: open
  name: OpenClinica REST API
  slug: open-openclinica
common:
- group: other
  href: https://artifacts.apis.io/openclinica/capabilities/openclinica-capability-edges.yml
  title: OpenClinica Business Capability Map
  type: CapabilityMap
  url: capabilities/openclinica-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.openclinica.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.openclinica.com/feed/
- group: agent
  href: https://artifacts.apis.io/openclinica/agentic-access/openclinica-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openclinica-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openclinica/security/openclinica-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openclinica-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openclinica/security/openclinica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openclinica-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openclinica/authentication/openclinica-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openclinica-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenClinica
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openclinica
- group: company
  title: ''
  type: Website
  url: https://www.openclinica.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openclinica.com/oc4/how-and-when-to-use-apis/
- group: commercial
  href: https://artifacts.apis.io/openclinica/plans/openclinica-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openclinica-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openclinica/rate-limits/openclinica-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openclinica-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openclinica/finops/openclinica-finops.yml
  title: ''
  type: FinOps
  url: finops/openclinica-finops.yml
created: '2026-07-05'
description: OpenClinica is a clinical-trial electronic data capture (EDC) and clinical data management platform used to build studies, capture case report form (CRF) data, schedule study events, and manage participants across sites. It ships as a free, open-source Community Edition (LGPL) and as a fully supported, hosted Enterprise Edition. OpenClinica exposes a documented REST web services API - authenticated with OAuth 2.0 bearer tokens - for programmatically adding and updating participants (single and bulk), scheduling and updating study events, and importing and retrieving clinical data. Data is interchanged using the CDISC ODM (Operational Data Model) standard as XML or JSON, so studies remain portable and standards-based.
finops:
- has_sources: true
  method: generated
  name: OpenClinica Finops
  primary_unit: ''
  service_category: Clinical Data Management
  slug: openclinica-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openclinica.png
layout: provider
modified: '2026-10-06'
name: OpenClinica
nav: Providers
network: true
overview: 'OpenClinica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Bulk Operations API, Clinical Data API, and 3 more. Tagged areas include Clinical Trials, Electronic Data Capture, EDC, Clinical Data Management, and CDISC ODM.


  The OpenClinica catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenClinica''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: OpenClinica Plans Pricing
  plan_count: 2
  slug: openclinica-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: OpenClinica Rate Limits
  slug: openclinica-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: OpenClinica API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: openclinica-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 12.1
      score: 9.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 21.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.17
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 19.1
    developer_ergonomics: 22.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 22.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/openclinica/openclinica-2026-08-07T190538.png
security:
- kind: authentication
  name: OpenClinica Authentication
  slug: openclinica-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenClinica Domain Security
  slug: openclinica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OpenClinica Trust Center
  slug: openclinica-trust-center
  summary_line: SOC 2, ISO 27001
slug: openclinica
tags:
- Clinical Trials
- Electronic Data Capture
- EDC
- Clinical Data Management
- CDISC ODM
- Healthcare
- Open Source
website: https://www.openclinica.com
---
