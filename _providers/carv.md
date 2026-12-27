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
- group: design
  href: https://artifacts.apis.io/carv/conformance/carv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carv-conformance.yml
- group: auth
  href: https://artifacts.apis.io/carv/well-known/carv-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/carv-help-security.txt
- group: agent
  href: https://artifacts.apis.io/carv/well-known/carv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carv-well-known.yml
- group: other
  href: https://artifacts.apis.io/carv/hosts/carv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carv-hosts.yml
- group: other
  href: https://artifacts.apis.io/carv/vendors/carv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carv-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carv.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.carv.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carv.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.carv.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.carv.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.carv.com/blog/agentic-ai-setup-for-retail-hiring
- group: docs
  title: ''
  type: Documentation
  url: https://help.carv.com/
- group: auth
  href: https://artifacts.apis.io/carv/security/carv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carv.com
- group: commercial
  href: https://artifacts.apis.io/carv/terms/carv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carv/privacy/carv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carv/eligibility/carv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carv/ai-preferences/carv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carv/data-license/carv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carv-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: The developer portal at https://app.carv.com returns a JavaScript-rendered shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://app.carv.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Carv provides an agentic AI platform for volume hiring, automating recruiting tasks such as candidate screening, scheduling, onboarding, and compliance. By deploying AI-driven agents, enterprises can reduce time-to-hire by up to 60%, cut admin costs, and scale hiring without adding headcount. The platform integrates with ATS and HR systems, offering a customizable library of agents for various recruitment workflows.
image: https://cdn.prod.website-files.com/65ccf250b7102b398ec21b32/67bd92d1da529b92af76ac2b_opengraph-image-small.png
layout: provider
modified: '2026-10-07'
name: CARV
nav: Providers
network: true
overview: 'CARV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hiring, AI Recruiting, Volume Hiring, Staffing, and Automation.


  CARV''s developer surface includes support, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 22.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.04
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 23.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carv/carv-2026-11-03T123430.png
security:
- kind: domain-security
  name: CARV Domain Security
  slug: carv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carv
tags:
- Hiring
- AI Recruiting
- Volume Hiring
- Staffing
- Automation
website: https://www.carv.com
---
