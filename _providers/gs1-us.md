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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gs1-us/plans/gs1-us-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gs1-us-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gs1-us/llms/gs1-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gs1-us-llms.txt
- group: other
  href: https://artifacts.apis.io/gs1-us/hosts/gs1-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gs1-us-hosts.yml
- group: other
  href: https://artifacts.apis.io/gs1-us/vendors/gs1-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gs1-us-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gs1us.org/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://community.gs1us.org/HigherLogic/Security/ResetPassword.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gs1us.org/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.connect.gs1us.org/pricing-travel
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.help.gs1us.org/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://www.help.gs1us.org/rapid-record-setup
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gs1us.org/
- group: auth
  href: https://artifacts.apis.io/gs1-us/security/gs1-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gs1-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gs1us.org
- group: commercial
  href: https://artifacts.apis.io/gs1-us/terms/gs1-us-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gs1-us-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gs1-us/privacy/gs1-us-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gs1-us-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gs1-us/eligibility/gs1-us-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gs1-us-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gs1-us/ai-preferences/gs1-us-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gs1-us-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gs1-us/data-license/gs1-us-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gs1-us-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: The GS1 US developer portal provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract is publicly available.
  evidence:
  - status: 200
    url: https://developer.gs1us.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: GS1 US is the US member organization of GS1, the global standards body for business communication. It provides a range of services including barcode issuance, product identification, data standards, and supply chain solutions to help businesses of all sizes streamline operations, improve traceability, and meet regulatory requirements. Through its web portal, GS1 US offers tools, resources, and support for obtaining UPCs, GTINs, GLNs, and other identifiers, as well as educational content and industry collaborations.
layout: provider
modified: '2026-10-14'
name: GS1 US
nav: Providers
network: true
overview: 'GS1 US is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Standards, Barcodes, Supply Chain, and Data.


  GS1 US''s developer surface includes pricing, changelog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: GS1 US Plans Pricing
  plan_count: 2
  slug: gs1-us-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 23.8
  previous_composite: 23.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gs1-us/gs1-us-2026-11-03T133121.png
security:
- kind: domain-security
  name: GS1 US Domain Security
  slug: gs1-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gs1-us
tags:
- Company
- Standards
- Barcodes
- Supply Chain
- Data
website: https://www.gs1us.org
---
