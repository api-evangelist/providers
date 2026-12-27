---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: API for Safe Software's FME platform, enabling data integration and automation.
  name: FME Platform API
  slug: fme-platform-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/safe-software/plans/safe-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/safe-software-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.safe.com/updates/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.safe.com/feed/
- group: auth
  href: https://artifacts.apis.io/safe-software/well-known/safe-software-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/safe-software-status-security.txt
- group: agent
  href: https://artifacts.apis.io/safe-software/well-known/safe-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safe-software-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.safe.com/site/terms
- group: auth
  title: ''
  type: Compliance
  url: https://trust.safe.com/
- group: design
  href: https://artifacts.apis.io/safe-software/conformance/safe-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safe-software-conformance.yml
- group: agent
  href: https://artifacts.apis.io/safe-software/llms/safe-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safe-software-llms.txt
- group: other
  href: https://artifacts.apis.io/safe-software/hosts/safe-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/safe-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/safe-software/vendors/safe-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/safe-software-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.safe.com/
- group: start
  title: ''
  type: SignUp
  url: https://community.safe.com/member/register
- group: auth
  title: ''
  type: Security
  url: https://fme.safe.com/security/
- group: auth
  href: https://artifacts.apis.io/safe-software/security/safe-software-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/safe-software-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/safe-software/security/safe-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safe-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.safe.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fme.safe.com
- group: docs
  title: ''
  type: Documentation
  url: https://fme.safe.com/get-started/
- group: docs
  title: ''
  type: APIReference
  url: https://fme.safe.com/platform/
- group: start
  title: ''
  type: GettingStarted
  url: https://fme.safe.com/get-started/
- group: operate
  title: ''
  type: Support
  url: https://support.safe.com/hc/en-us/p/Support
- group: company
  title: ''
  type: Blog
  url: https://fme.safe.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://fme.safe.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.safe.com/legal/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/safe-software/terms/safe-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/safe-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/safe-software/privacy/safe-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/safe-software-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/safe-software/eligibility/safe-software-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/safe-software-eligibility.yml
coverage:
  checked: '2026-10-03'
  detail: Developer portal pages render via JavaScript, preventing retrieval of a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://fme.safe.com/platform/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-03'
description: Safe Software builds FME, a powerful data integration platform that connects any data source to any destination, enabling organizations to automate complex workflows, perform spatial analytics, and leverage AI. With over 25,000 customers worldwide, Safe Software helps turn data into actionable insights across industries such as transportation, utilities, government, and more.
finops:
- has_sources: true
  method: derived
  name: Safe Software Finops
  primary_unit: ''
  service_category: ''
  slug: safe-software-finops
  template: true
image: https://cdn.safe.com/wp-content/uploads/2023/03/18102711/safe-social.jpg
layout: provider
modified: '2026-10-06'
name: Safe Software
nav: Providers
network: true
overview: 'Safe Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Integration, Spatial Analytics, Artificial Intelligence, and Enterprise.


  Safe Software''s developer surface includes engineering blog, signup flow, documentation, API reference, getting-started guide, support, pricing, and 21 more developer resources.'
plans:
- name: Safe Software Plans Pricing
  plan_count: 3
  slug: safe-software-plans-pricing
random_paper: 15
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 38.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 39.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/safe-software/safe-software-2026-10-11T125501.png
security:
- kind: domain-security
  name: Safe Software Domain Security
  slug: safe-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Safe Software Trust Center
  slug: safe-software-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: safe-software
tags:
- Company
- Data Integration
- Spatial Analytics
- Artificial Intelligence
- Enterprise
website: https://www.safe.com
---
