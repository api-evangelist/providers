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
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://pontera.com/
- group: start
  title: ''
  type: Login
  url: https://advisor.pontera.com/
- group: operate
  title: ''
  type: Support
  url: https://www.pontera.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.pontera.com/resources
- group: build
  title: ''
  type: Integrations
  url: https://www.pontera.com/product/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pontera.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pontera.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/pontera/security/pontera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pontera-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.pontera.com/
- group: auth
  title: ''
  type: Security
  url: https://www.pontera.com/product/security/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/pontera/security/pontera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pontera-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pontera/security/pontera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pontera-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pontera/llms/pontera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pontera-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pontera/terms/pontera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pontera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pontera/privacy/pontera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pontera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pontera/eligibility/pontera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pontera-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pontera/ai-preferences/pontera-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pontera-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pontera/data-license/pontera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pontera-data-license.yml
created: '2026-07-17'
description: Pontera (formerly FeeX; legal entity Pontera Solutions Inc.) is a wealthtech platform that lets financial advisors securely manage, rebalance, and report on clients' held-away workplace-sponsored retirement accounts — 401(k), 401(a), 403(b), 457, TSP, and certain 529 plans — without a rollover. Accounts connect through a client-permissioned, credential-free workflow designed to avoid triggering custody under SEC Rule 206(4)-2, with an un-editable audit log for supervision. Pontera integrates with portfolio-management, reporting, billing, and supervision systems (Orion, Addepar, Black Diamond, Morningstar and others) but publishes no public developer API. Backed by ICONIQ Capital and Lightspeed Venture Partners.
image: https://framerusercontent.com/images/alnXDx1vyv9KGoFm8YjGhdmuTQ.jpg
layout: provider
modified: '2026-07-20'
name: Pontera
nav: Providers
network: true
overview: 'Pontera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, WealthTech, Retirement, and 401k.


  Pontera''s developer surface includes support, engineering blog, and 16 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 19.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pontera/pontera-2026-09-02T151725.png
security:
- kind: domain-security
  name: Pontera Domain Security
  slug: pontera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pontera Vulnerability Disclosure
  slug: pontera-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Pontera Trust Center
  slug: pontera-trust-center
  summary_line: SOC 2, SOC 2 Type 2, ISO 27001, ISO 27017, ISO 27018, CSA STAR Level 1, PCI DSS
slug: pontera
tags:
- Company
- Fintech
- WealthTech
- Retirement
- 401k
- Financial Advisors
- Retirement Planning
- Security
website: https://pontera.com/
---
