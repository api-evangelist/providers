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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: RESTful create, list, get, update, and delete access to Fluxx model records such as GrantRequest, Organization, and RequestTransaction under /api/rest/v2/{model}. Supports column selection (cols), rec
  name: Fluxx Records API
  slug: fluxx-grants-records-api
- description: OAuth 2.0 authorization for the Fluxx REST API. Administrators register an application at /oauth/applications on their instance to obtain a client ID and client secret, then exchange them for an acces
  name: Fluxx OAuth API
  slug: fluxx-grants-oauth-api
- description: Access to files and documents attached to grant records, exposed through Fluxx document models (such as ModelDocument) under /api/rest/v2/{model}. Used to list and retrieve attachments associated with
  name: Fluxx Documents API
  slug: fluxx-grants-documents-api
- description: RESTful access to Fluxx people and organization records - the User and Organization models under /api/rest/v2/{model} that represent grantees, grantseekers, staff, and funding organizations. Endpoints
  name: Fluxx Users and Organizations API
  slug: fluxx-grants-users-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://www.fluxx.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fluxx.io/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/fluxx-grants/security/fluxx-grants-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fluxx-grants-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fluxx-grants/security/fluxx-grants-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fluxx-grants-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fluxx-grants/security/fluxx-grants-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluxx-grants-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fluxx
- group: company
  title: ''
  type: Website
  url: https://www.fluxx.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fluxxlabs
- group: docs
  title: ''
  type: Documentation
  url: https://www.fluxx.io/resource-center
- group: other
  href: https://artifacts.apis.io/fluxx-grants/compliance/fluxx-grants-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fluxx-grants-compliance.yml
created: '2026-07-05'
description: Fluxx is a cloud grants management platform for foundations, government agencies, corporations, and nonprofits, covering the full grant lifecycle from funding announcement through pre-award applications, post-award payments, and measurement and evaluation. Fluxx Grantmaker includes a RESTful API (REST API v2) available to customers for building custom integrations with financial, CRM, and business-intelligence systems. The API is exposed per-client on each customer's own Fluxx instance under https://{client}.fluxx.io/api/rest/v2, is authenticated with OAuth 2.0 credentials created in that instance, and is driven by a dynamic, instance-specific data model whose reference documentation is generated at /api/rest/v2/doc for each deployment. Because the surface is per-instance and gated behind an authenticated customer deployment, the endpoints below are honestly modeled from Fluxx's documented REST v2 conventions rather than pulled from a single public reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fluxx-grants.png
layout: provider
modified: '2026-10-06'
name: Fluxx
nav: Providers
network: true
overview: 'Fluxx is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Grants Management, Grantmaking, Non-Profit, Philanthropy, and Foundations.


  Fluxx''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.04
  coverage:
    artifact_dirs: 7
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 14.3
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fluxx-grants/fluxx-grants-2026-07-25T214848.png
security:
- kind: domain-security
  name: Fluxx Domain Security
  slug: fluxx-grants-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fluxx Vulnerability Disclosure
  slug: fluxx-grants-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fluxx Trust Center
  slug: fluxx-grants-trust-center
  summary_line: SOC 2, ISO 27001
slug: fluxx-grants
tags:
- Grants Management
- Grantmaking
- Non-Profit
- Philanthropy
- Foundations
- REST API
website: https://www.fluxx.io/
---
