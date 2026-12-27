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
- description: API for FormsByState developer resources and documentation.
  name: FormsByState API
  slug: formsbystate-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/formsbystate-com/plans/formsbystate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formsbystate-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/formsbystate-com/security/formsbystate-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/formsbystate-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/formsbystate-com/llms/formsbystate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formsbystate-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/formsbystate-com/well-known/formsbystate-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/formsbystate-com-security.txt
- group: agent
  href: https://artifacts.apis.io/formsbystate-com/well-known/formsbystate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formsbystate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/formsbystate-com/hosts/formsbystate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formsbystate-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formsbystate-com/vendors/formsbystate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formsbystate-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formsbystate.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formsbystate.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://formsbystate.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://formsbystate.com/guides/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://formsbystate.com/developers/
- group: auth
  href: https://artifacts.apis.io/formsbystate-com/security/formsbystate-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/formsbystate-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/formsbystate-com/security/formsbystate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formsbystate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formsbystate.com/
coverage:
  checked: '2026-11-08'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://formsbystate.com/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: FormsByState provides state-specific legal and business document templates for all 50 US states and DC. Users can generate leases, eviction notices, LLC agreements, NDAs, bills of sale, certified payroll forms, and more, with statute citations. Documents are previewable for free and purchasable as PDF or Word. The service also offers an MCP server for AI assistants.
image: https://formsbystate.com/og/site-en.png
layout: provider
modified: '2026-11-08'
name: FormsByState
nav: Providers
network: true
overview: 'FormsByState is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Documents, US, and Templates.


  FormsByState''s developer surface includes pricing, documentation, and 13 more developer resources.'
plans:
- name: FormsByState Plans Pricing
  plan_count: 7
  slug: formsbystate-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 22.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formsbystate-com/formsbystate-com-2026-12-08T210508.png
security:
- kind: domain-security
  name: FormsByState Domain Security
  slug: formsbystate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FormsByState Vulnerability Disclosure
  slug: formsbystate-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: formsbystate-com
tags:
- Company
- Legal
- Documents
- US
- Templates
website: https://formsbystate.com/
---
