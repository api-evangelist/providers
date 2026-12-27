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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/govwell/security/govwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govwell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://govwell.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.govwell.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.govwell.com/en/
- group: start
  title: ''
  type: Login
  url: https://app.govwell.com/login
- group: company
  title: ''
  type: Blog
  url: https://govwell.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://govwell.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://govwell.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/govwell/security/govwell-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/govwell-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/govwell/llms/govwell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govwell-llms.txt
- group: other
  href: https://artifacts.apis.io/govwell/privacy/govwell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/govwell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/govwell/compliance/govwell-compliance.yml
  title: ''
  type: Attestations
  url: compliance/govwell-compliance.yml
created: '2026-07-17'
description: GovWell is a cloud-based AI operating system for modern local and county government, used by municipal and county agencies across 40+ U.S. states to digitize and automate civic services. The platform replaces paper and legacy systems with online workflows for permitting, licensing, planning and zoning, and code enforcement, and layers on AI capabilities including AutoCheck, which automatically reviews applications for errors and missing documentation before submission, and a 24/7 AI Community Assistant that answers resident questions. GovWell serves both government staff, who manage plan reviews, inspections, applications, payments, and renewals, and applicants and contractors, who submit and track requests through a self-service jurisdiction portal. The company is backed by Insight Partners and is an Esri partner. GovWell does not publish a public developer API, SDKs, or a .well-known discovery surface; this profile captures its identity and public trust/security posture.
image: https://cdn.prod.website-files.com/697732d0a9e7ed6e5a43811f/6990ab09889d6924cb697e7f_Open%20Graph%20Image.png
layout: provider
modified: '2026-07-19'
name: GovWell
nav: Providers
network: true
overview: 'GovWell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, GovTech, Local Government, and Permitting.


  GovWell''s developer surface includes documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 13.3
      score: 16.5
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/govwell/govwell-2026-07-25T220141.png
security:
- kind: domain-security
  name: GovWell Domain Security
  slug: govwell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GovWell Trust Center
  slug: govwell-trust-center
  summary_line: trust center published
slug: govwell
tags:
- Company
- Government
- GovTech
- Local Government
- Permitting
- Licensing
- Code Enforcement
- Planning and Zoning
website: https://govwell.com/
---
