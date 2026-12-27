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
  href: https://artifacts.apis.io/mitek-systems/plans/mitek-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mitek-systems-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mitek-systems/llms/mitek-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mitek-systems-llms.txt
- group: other
  href: https://artifacts.apis.io/mitek-systems/hosts/mitek-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mitek-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/mitek-systems/vendors/mitek-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mitek-systems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.miteksystems.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.miteksystems.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.miteksystems.com/products/biometric-authentication/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.miteksystems.com/newsroom
- group: auth
  href: https://artifacts.apis.io/mitek-systems/security/mitek-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mitek-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.miteksystems.com
- group: company
  title: ''
  type: Blog
  url: https://www.miteksystems.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.miteksystems.com/support
- group: docs
  title: ''
  type: Documentation
  url: https://www.miteksystems.com/support
- group: commercial
  href: https://artifacts.apis.io/mitek-systems/terms/mitek-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mitek-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mitek-systems/privacy/mitek-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mitek-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mitek-systems/eligibility/mitek-systems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mitek-systems-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mitek-systems/data-license/mitek-systems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mitek-systems-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: Documentation site renders via JavaScript and provides no machine‑readable spec.
  evidence:
  - status: 200
    url: https://docs.miteksystems.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: Mitek Systems provides digital identity verification and fraud detection solutions, offering products such as mobile check deposit, biometric authentication, and AI‑driven fraud defense. The company serves financial institutions, enterprises, and developers with APIs for identity verification, document liveness, and compliance workflows, enabling secure onboarding and transaction security across channels.
image: https://www.miteksystems.com/files/styles/rectangle_xl/public/img/misc/mitek-social-sharing-image-2026-en.jpg?itok=9OSwz-1D
layout: provider
modified: '2026-10-14'
name: Mitek Systems
nav: Providers
network: true
overview: 'Mitek Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity Verification, Fraud Prevention, and Financial Services.


  Mitek Systems'' developer surface includes pricing, engineering blog, support, documentation, and 13 more developer resources.'
plans:
- name: Mitek Systems Plans Pricing
  plan_count: 2
  slug: mitek-systems-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.78
  coverage:
    artifact_dirs: 16
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.8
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
screenshot: https://apis.io/screenshots/mitek-systems/mitek-systems-2026-11-03T135705.png
security:
- kind: domain-security
  name: Mitek Systems Domain Security
  slug: mitek-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mitek-systems
tags:
- Company
- Identity Verification
- Fraud Prevention
- Financial Services
website: https://www.miteksystems.com
---
