---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Filehub provides a no‑code automation platform with API endpoints for document workflows, invoicing, data extraction and integrations.
  name: Filehub API
  slug: filehub-api
artifact_total: 3
common:
- group: start
  title: ''
  type: Login
  url: https://filehub.one/de/login
- group: commercial
  href: https://artifacts.apis.io/filehub/plans/filehub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filehub-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/filehub/hosts/filehub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filehub-hosts.yml
- group: other
  href: https://artifacts.apis.io/filehub/vendors/filehub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filehub-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://filehub.one/solutions/management
- group: operate
  title: ''
  type: ChangeLog
  url: https://filehub.one/changelog
- group: auth
  href: https://artifacts.apis.io/filehub/security/filehub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filehub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filehub.one/
- group: operate
  title: ''
  type: Support
  url: https://filehub.one/contact-us
- group: company
  title: ''
  type: Blog
  url: https://filehub.one/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://filehub.one/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://filehub.one/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filehub.one/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filehub.one/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/filehub/workspace
- group: commercial
  href: https://artifacts.apis.io/filehub/terms/filehub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/filehub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/filehub/privacy/filehub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/filehub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/filehub/eligibility/filehub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/filehub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/filehub/ai-preferences/filehub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/filehub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/filehub/data-license/filehub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/filehub-data-license.yml
coverage:
  checked: '2026-10-16'
  detail: The API reference page https://filehub.one/api returns a 404 and provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 404
    url: https://filehub.one/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-16'
description: filehub GmbH provides a no‑code automation platform that connects apps, portals and software to automate document flows such as invoice download, data extraction, archiving and workflow management. It serves finance, procurement, sales and operations teams with templates, integrations and compliance‑ready processes, offering a free plan and paid tiers for enterprises.
image: https://cdn.filehub.one/images/facebook-card.png
layout: provider
modified: '2026-10-16'
name: filehub GmbH
nav: Providers
network: true
overview: 'filehub GmbH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Document Management, Finance, Procurement, and Software-as-a-Service.


  filehub GmbH''s developer surface includes changelog, support, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: filehub GmbH Plans Pricing
  plan_count: 7
  slug: filehub-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 25.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.55
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 19.0
  previous_composite: 24.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/filehub/filehub-2026-11-03T132000.png
security:
- kind: domain-security
  name: filehub GmbH Domain Security
  slug: filehub-domain-security
  summary_line: TLSv1.3 · DMARC
slug: filehub
tags:
- Automation
- Document Management
- Finance
- Procurement
- Software-as-a-Service
website: https://filehub.one/
---
