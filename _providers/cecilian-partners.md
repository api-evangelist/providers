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
api_count: 1
apis:
- description: API for developers and homebuilders to integrate with Cecian's Residential OS platform.
  name: Residential OS API
  slug: residential-os-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cecilian-partners/hosts/cecilian-partners-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cecilian-partners-hosts.yml
- group: other
  href: https://artifacts.apis.io/cecilian-partners/vendors/cecilian-partners-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cecilian-partners-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cecilianpartners.com/legals/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cecilianpartners.com/legals/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.cecilianpartners.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.cecilianpartners.com/team-member-filters/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cecilianpartners.com/customer/developers
- group: auth
  href: https://artifacts.apis.io/cecilian-partners/security/cecilian-partners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cecilian-partners-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cecilianpartners.com/
- group: commercial
  href: https://artifacts.apis.io/cecilian-partners/terms/cecilian-partners-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cecilian-partners-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cecilian-partners/privacy/cecilian-partners-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cecilian-partners-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cecilian-partners/eligibility/cecilian-partners-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cecilian-partners-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cecilian-partners/ai-preferences/cecilian-partners-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cecilian-partners-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cecilian-partners/data-license/cecilian-partners-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cecilian-partners-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: Developer portal provides only HTML pages with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.cecilianpartners.com/customer/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Cecilian Partners is a PropTech company delivering the Residential OS® platform for homebuilders and developers. Their solution provides interactive 3D maps, resident engagement tools, inventory insights, and workflow management, serving over 200 clients nationwide. The platform is SOC 2 compliant, ranked in Inc. 5000, and recognized by industry awards for innovation and workplace excellence.
image: https://cdn.prod.website-files.com/6604e9aa5ea2c90f987ad109/66263e94dea67e4b629b6a2b_Open%20graph.jpeg
layout: provider
modified: '2026-10-07'
name: Cecilian Partners
nav: Providers
network: true
overview: Cecilian Partners is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include PropTech, Home Builders, Developers, ERP, and Interactive Maps.
random_paper: 28
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cecilian-partners/cecilian-partners-2026-11-03T123547.png
security:
- kind: domain-security
  name: Cecilian Partners Domain Security
  slug: cecilian-partners-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cecilian-partners
tags:
- PropTech
- Home Builders
- Developers
- ERP
- Interactive Maps
- CRM
- Community Management
- Real Estate Development
website: https://www.cecilianpartners.com/
---
