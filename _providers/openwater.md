---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Openwater Webhooks
  slug: openwater-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/openwater/plans/openwater-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openwater-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openwater/asyncapi/openwater-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openwater-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/openwater/authentication/openwater-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openwater-authentication.yml
- group: design
  href: https://artifacts.apis.io/openwater/conformance/openwater-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openwater-conformance.yml
- group: auth
  href: https://artifacts.apis.io/openwater/well-known/openwater-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openwater-help-security.txt
- group: agent
  href: https://artifacts.apis.io/openwater/well-known/openwater-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openwater-well-known.yml
- group: other
  href: https://artifacts.apis.io/openwater/hosts/openwater-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openwater-hosts.yml
- group: other
  href: https://artifacts.apis.io/openwater/vendors/openwater-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openwater-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://openwater.com/press
- group: start
  title: ''
  type: GettingStarted
  url: http://help.getopenwater.com/en/articles/1300194-configure-and-setup-your-categories
- group: auth
  href: https://artifacts.apis.io/openwater/security/openwater-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openwater-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openwater.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.getopenwater.com/en/collections/59233-api
- group: docs
  title: ''
  type: APIReference
  url: https://help.getopenwater.com/en/collections/59233-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.getopenwater.com/en/collections/59233-api
- group: company
  title: ''
  type: Blog
  url: https://openwater.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://openwater.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openwater.com/privacy-policy
coverage:
  checked: '2026-11-16'
  detail: API requires an API key and X-ClientKey header, blocking unauthenticated access.
  evidence:
  - status: 200
    url: https://help.getopenwater.com/en/articles/3110614-openwater-rest-api
  reason: auth-required
  state: gated
created: '2026-11-16'
description: Openwater provides a cloud‑based platform for managing awards, abstracts, grants, scholarships, fellowships, and applications. Their software helps organizations streamline submission, review, and decision processes across education, research, and nonprofit sectors. Openwater integrates with iMIS, Salesforce, and Higher Logic, offering AI‑enhanced tools for workflow automation, reporting, and compliance. The company emphasizes data security, user‑friendly interfaces, and customizable workflows for institutions of all sizes.
layout: provider
modified: '2026-11-16'
name: Openwater
nav: Providers
network: true
overview: 'Openwater is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Application Management, Grants, and Education.


  The Openwater catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Openwater''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Openwater Plans Pricing
  plan_count: 6
  slug: openwater-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 18.4
      score: 21.7
      weight: 0.15
    base: 38.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Openwater Authentication
  slug: openwater-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Openwater Domain Security
  slug: openwater-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openwater
tags:
- Company
- Software-as-a-Service
- Application Management
- Grants
- Education
website: https://openwater.com/
---
