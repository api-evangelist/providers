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
- group: other
  href: https://artifacts.apis.io/leadalpes-fr/hosts/leadalpes-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadalpes-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadalpes-fr/vendors/leadalpes-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadalpes-fr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadalpes.fr/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadalpes.fr/confidentialite
- group: auth
  href: https://artifacts.apis.io/leadalpes-fr/security/leadalpes-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadalpes-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadalpes.fr/
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.leadalpes.fr/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lead Alpes provides automation and AI solutions for small and medium-sized enterprises (SMEs). Their platform offers workflows, CRM, reporting, and invoicing tools designed to streamline business processes without complex setups. By integrating various SaaS services, Lead Alpes helps companies automate repetitive tasks, improve data management, and enhance productivity across departments.
image: https://leadalpes.fr/logos/leadalpes-logo-tagline.png
layout: provider
modified: '2026-11-15'
name: Lead Alpes
nav: Providers
network: true
overview: Lead Alpes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Artificial Intelligence, Small Business, Workflows, and CRM.
random_paper: 0
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadalpes-fr/leadalpes-fr-2026-12-08T224116.png
security:
- kind: domain-security
  name: Lead Alpes Domain Security
  slug: leadalpes-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: leadalpes-fr
tags:
- Automation
- Artificial Intelligence
- Small Business
- Workflows
- CRM
website: https://leadalpes.fr/
---
