---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://www.usaa.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usaa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usaa
- group: docs
  title: ''
  type: Documentation
  url: https://www.financialdataexchange.org/FDX/FDX/News/Spotlights/Member%20Spotlight%20USAA.aspx
- group: commercial
  href: https://artifacts.apis.io/usaa/plans/usaa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usaa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/usaa/rate-limits/usaa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usaa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usaa/finops/usaa-finops.yml
  title: ''
  type: FinOps
  url: finops/usaa-finops.yml
- group: auth
  href: https://artifacts.apis.io/usaa/security/usaa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usaa-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.usaa.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/usaa/security/usaa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usaa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/usaa/well-known/usaa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usaa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/usaa/well-known/usaa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usaa-security.txt
- group: auth
  href: https://artifacts.apis.io/usaa/authentication/usaa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usaa-authentication.yml
- group: design
  href: https://artifacts.apis.io/usaa/conformance/usaa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usaa-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usaa/llms/usaa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usaa-llms.txt
created: '2024-12-03'
description: USAA (United Services Automobile Association) is a Fortune 100 financial services group offering banking, investing, and insurance products exclusively to people and families who serve, or have served, in the United States military. USAA does not publish a first-party public developer portal or downloadable API specifications. Third-party access to member financial data is delivered through consumer-permissioned open-banking aggregators — Plaid, Mastercard Open Banking (formerly Flinks), and BankSync — using OAuth 2.0 tokenized authorization rather than shared credentials. USAA is an active member and board participant of the Financial Data Exchange (FDX) and helps shape the FDX API standard for secure open finance data sharing in the US.
finops:
- has_sources: true
  method: generated
  name: USAA Finops
  primary_unit: ''
  service_category: Financial Services
  slug: usaa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/usaa.png
json_schemas:
- name: USAA Bank Account
  property_count: 9
  slug: usaa-bank-account
- name: USAA Transaction
  property_count: 11
  slug: usaa-transaction
json_structures:
- name: USAA Bank Account Structure
  property_count: 0
  slug: usaa-bank-account-structure
jsonld:
- class_count: 2
  name: Us Usaa Context
  property_count: 12
  slug: us-usaa-context
layout: provider
modified: '2026-07-25'
name: USAA
nav: Providers
network: true
overview: 'USAA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Insurance, Military Finance, and Open Banking.


  The USAA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  USAA''s developer surface includes documentation, authentication, and 13 more developer resources.'
plans:
- name: USAA Plans Pricing
  plan_count: 1
  slug: usaa-plans-pricing
press:
- date: ''
  title: USAA selects Quavo's AI to strengthen compliance
  url: https://fintech.global/2025/09/04/usaa-selects-quavos-ai-to-strengthen-compliance/
- date: ''
  title: USAA revamps mobile app
  url: https://www.bankingdive.com/news/usaa-revamps-mobile-app/622303/
- date: ''
  title: USAA to use AI and gen AI across operations
  url: https://www.linkedin.com/posts/autofinancenews_usaa-aims-to-unplug-the-keyboard-with-gen-activity-7319068655399407616-yGkE
- date: ''
  title: 'USAA CIO on Generative AI: ''Relentless Learners Will Create ...'
  url: https://deloitte.wsj.com/sustainable-business/usaa-cio-on-generative-ai-relentless-learners-will-create-the-future-3ad0c760
- date: ''
  title: Responsible Use of Artificial Intelligence
  url: https://www.usaa.com/about/artificial-intelligence/
random_paper: 6
rate_limits:
- limit_count: 1
  name: USAA Rate Limits
  slug: usaa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: USAA — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: usaa-jsonschema-spectral-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 20.4
      score: 18.1
      weight: 0.15
    base: 17.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.3
    catalog_earned_first_party: 0.0
    catalog_gap: 72.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 28.0
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/usaa/usaa-2026-06-20T200644.png
security:
- kind: authentication
  name: USAA Authentication
  slug: usaa-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: USAA Domain Security
  slug: usaa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: USAA Vulnerability Disclosure
  slug: usaa-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: usaa
tags:
- Financial Services
- Banking
- Insurance
- Military Finance
- Open Banking
- Open Finance
- Financial Data Exchange
- United States
- Fortune 100
website: https://www.usaa.com
---
