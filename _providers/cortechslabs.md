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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to Cortechs AI medical imaging solutions and related data. Documentation is available at the resources page.
  name: Cortechs AI Solutions API
  slug: cortechs-ai-solutions-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cortechslabs/well-known/cortechslabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cortechslabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/cortechslabs/hosts/cortechslabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cortechslabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/cortechslabs/vendors/cortechslabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cortechslabs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cortechs.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cortechs.ai/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://www.cortechs.ai/about/team/
- group: auth
  href: https://artifacts.apis.io/cortechslabs/security/cortechslabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cortechslabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cortechs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.cortechs.ai/resources/
- group: company
  title: ''
  type: Blog
  url: https://www.cortechs.ai/category/blogs/
- group: operate
  title: ''
  type: Support
  url: https://www.cortechs.ai/customer-support/
- group: operate
  title: ''
  type: Contact
  url: https://www.cortechs.ai/contact/
- group: commercial
  href: https://artifacts.apis.io/cortechslabs/terms/cortechslabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cortechslabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cortechslabs/privacy/cortechslabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cortechslabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cortechslabs/eligibility/cortechslabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cortechslabs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cortechslabs/data-license/cortechslabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cortechslabs-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.cortechs.ai/openapi.json
  - status: 404
    url: https://api.cortechs.ai/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: Cortechslabs is a technology-focused company that appears in the API Evangelist harvest backlog as a secondary-market stub. While detailed public information is limited, the company is presumed to develop software solutions and APIs. Further investigation is required to uncover its product offerings, documentation, and API endpoints. This placeholder description will be refined as more evidence becomes available.
image: https://www.cortechs.ai/wp-content/uploads/2024/08/Website-Featured-Image.png
layout: provider
modified: '2026-10-11'
name: Cortechslabs
nav: Providers
network: true
overview: 'Cortechslabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Medical Imaging, Brain Segmentation, and Healthcare.


  Cortechslabs'' developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 15.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cortechslabs/cortechslabs-2026-11-03T125403.png
security:
- kind: domain-security
  name: Cortechslabs Domain Security
  slug: cortechslabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cortechslabs
tags:
- Company
- Artificial Intelligence
- Medical Imaging
- Brain Segmentation
- Healthcare
website: https://www.cortechs.ai
---
