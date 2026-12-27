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
- group: agent
  href: https://artifacts.apis.io/composite/well-known/composite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/composite-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.composite.com/
- group: other
  href: https://artifacts.apis.io/composite/hosts/composite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/composite-hosts.yml
- group: other
  href: https://artifacts.apis.io/composite/vendors/composite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/composite-vendors.yml
- group: auth
  href: https://artifacts.apis.io/composite/security/composite-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/composite-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/composite/security/composite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/composite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://composite.com
- group: company
  title: ''
  type: Blog
  url: https://composite.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://composite.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://composite.com/terms
- group: operate
  title: ''
  type: Support
  url: https://composite.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://composite.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://composite.com
- group: commercial
  href: https://artifacts.apis.io/composite/terms/composite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/composite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/composite/privacy/composite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/composite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/composite/eligibility/composite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/composite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/composite/ai-preferences/composite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/composite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/composite/data-license/composite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/composite-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: The provider's website renders only a JavaScript shell, preventing machine‑readable API documentation from being accessed.
  evidence:
  - status: 200
    url: https://composite.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Composite (Composite Sciences, Inc.) is an AI‑powered browser autopilot that runs locally in Chrome, Edge, or Arc to automate repetitive web tasks. The platform lets users describe a task in natural language and watches it get done, offering a free beta with no setup required. It targets professionals seeking to streamline data entry, research, CRM updates, and other browser‑based workflows, providing a downloadable product at zero cost. Founded in 2024 and based in San Francisco, Composite integrates AI to predict user actions, extract information, and interact with web applications without requiring custom API integrations.
image: https://imagedelivery.net/ihXHxFMfVWH7HR2jdEkB_A/08358984-b75b-4af6-af40-fa319c9ce000/optimal
layout: provider
modified: '2026-10-29'
name: Composite
nav: Providers
network: true
overview: 'Composite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Browser, Software-as-a-Service, and Productivity.


  Composite''s developer surface includes engineering blog, support, pricing, signup flow, and 14 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.27
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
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
  previous_composite: 13.3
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
screenshot: https://apis.io/screenshots/composite/composite-2026-11-03T125018.png
security:
- kind: domain-security
  name: Composite Domain Security
  slug: composite-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Composite Trust Center
  slug: composite-trust-center
  summary_line: SOC 2
slug: composite
tags:
- Artificial Intelligence
- Automation
- Browser
- Software-as-a-Service
- Productivity
- Company
website: https://composite.com
---
