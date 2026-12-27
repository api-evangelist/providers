---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/adentris/well-known/adentris-adentris-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adentris-adentris-security.txt
- group: commercial
  href: https://artifacts.apis.io/adentris/plans/adentris-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adentris-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.adentris.com/trust
- group: auth
  href: https://artifacts.apis.io/adentris/security/adentris-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/adentris-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/adentris/llms/adentris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adentris-llms.txt
- group: auth
  href: https://artifacts.apis.io/adentris/well-known/adentris-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adentris-www-security.txt
- group: auth
  href: https://artifacts.apis.io/adentris/well-known/adentris-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adentris-security.txt
- group: auth
  href: https://artifacts.apis.io/adentris/well-known/adentris-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adentris-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/adentris/well-known/adentris-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adentris-well-known.yml
- group: other
  href: https://artifacts.apis.io/adentris/hosts/adentris-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adentris-hosts.yml
- group: other
  href: https://artifacts.apis.io/adentris/vendors/adentris-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adentris-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adentris.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adentris.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.adentris.com/sign-in
- group: auth
  href: https://artifacts.apis.io/adentris/security/adentris-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adentris-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/adentris/security/adentris-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adentris-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adentris/security/adentris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adentris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adentris.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.adentris.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.adentris.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://adentris.com/pricing
- group: operate
  title: ''
  type: ContactSales
  url: https://adentris.com/contact-sales
created: '2026-12-06'
description: Adentris is an AI-driven platform focused on healthcare revenue integrity and compliance. It offers tools for prior authorization, medical coding, appeals management, and discharge summary automation, promising rapid deployment within 30 days. The service aims to reduce claim denials, improve billing accuracy, and streamline compliance workflows for providers and payers.
image: https://adentris.com/assets/logos/adentris-mark.svg
layout: provider
modified: '2026-12-06'
name: Adentris
nav: Providers
network: true
overview: 'Adentris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Revenue-Integrity, and Compliance.


  Adentris'' developer surface includes documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Adentris Plans Pricing
  plan_count: 3
  slug: adentris-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 12.1
      score: 19.3
      weight: 0.15
    base: 23.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 24.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adentris/adentris-2026-12-08T091115.png
security:
- kind: domain-security
  name: Adentris Domain Security
  slug: adentris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adentris Vulnerability Disclosure
  slug: adentris-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Adentris Trust Center
  slug: adentris-trust-center
  summary_line: SOC 2, HIPAA
slug: adentris
tags:
- Company
- Artificial Intelligence
- Healthcare
- Revenue-Integrity
- Compliance
- Platform
website: https://www.adentris.com
---
