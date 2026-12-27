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
artifact_total: 1
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tolemi.com/
- group: design
  href: https://artifacts.apis.io/tolemi/lifecycle/tolemi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tolemi-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/tolemi/hosts/tolemi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tolemi-hosts.yml
- group: other
  href: https://artifacts.apis.io/tolemi/vendors/tolemi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tolemi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tolemi/security/tolemi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tolemi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tolemi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tolemi.com/blog/spotlight
- group: other
  title: ''
  type: CaseStudies
  url: https://www.tolemi.com/blog/case-studies
- group: operate
  title: ''
  type: Support
  url: https://support.tolemi.com/home/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tolemi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tolemi.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tolemi.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.tolemi.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.tolemi.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/tolemi
coverage:
  checked: '2026-12-24'
  detail: Tolemi sells BuildingBlocks, Slate and PubliCity as configured government SaaS with no developer docs, API reference or public contract anywhere on tolemi.com or its HappyFox help center (a knowledge-base search for "api" returns nothing); the only API trace is an undocumented "Graph API" monitor on its Better Stack status page.
  evidence:
  - status: 200
    url: https://www.tolemi.com/
  - status: 200
    url: https://support.tolemi.com/kb/search/?q=api
  - status: 200
    url: https://status.tolemi.com/
  - status: 404
    url: https://www.tolemi.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tolemi is a civic technology company that provides data integration, spatial insights, and workflow automation software to state and local governments. Its platform connects siloed municipal data such as sales, permits, code enforcement, and utilities, delivering automated property registration, inspection, and compliance workflows. The software supports programs for long‑term rental licensing, short‑term rental identification, vacant property registries, and affordable‑housing mapping.
image: https://tolemi-mkting.netlify.app/uploads/og/tolemi-og.png
layout: provider
modified: '2026-12-24'
name: Tolemi
nav: Providers
network: true
overview: 'Tolemi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Civic Technology, Data Integration, Spatial Insights, Workflow Automation, and Government Software.


  Tolemi''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 13.3
      score: 13.3
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tolemi Domain Security
  slug: tolemi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tolemi
tags:
- Civic Technology
- Data Integration
- Spatial Insights
- Workflow Automation
- Government Software
- Housing Policy
- Property Management
website: https://www.tolemi.com/
---
