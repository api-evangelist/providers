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
- group: auth
  href: https://artifacts.apis.io/esusu/security/esusu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esusu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.esusurent.com/
- group: start
  title: Banks & Fintechs (Embedded Rent Reporting APIs)
  type: Portal
  url: https://www.esusurent.com/banks-fintechs
- group: operate
  title: Esusu Help Center
  type: Support
  url: https://esusu.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.esusurent.com/blog
- group: start
  title: Properties Login
  type: Login
  url: https://client.esusu.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.esusurent.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.esusurent.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.esusurent.com/security-at-esusu
- group: auth
  title: ''
  type: Compliance
  url: https://www.esusurent.com/security-at-esusu
- group: design
  href: https://artifacts.apis.io/esusu/conformance/esusu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esusu-conformance.yml
- group: auth
  href: https://artifacts.apis.io/esusu/security/esusu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/esusu-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/esusu/llms/esusu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esusu-llms.txt
- group: commercial
  href: https://artifacts.apis.io/esusu/terms/esusu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/esusu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/esusu/privacy/esusu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/esusu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/esusu/compliance/esusu-compliance.yml
  title: ''
  type: Attestations
  url: compliance/esusu-compliance.yml
- group: other
  href: https://artifacts.apis.io/esusu/eligibility/esusu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/esusu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/esusu/ai-preferences/esusu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/esusu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/esusu/data-license/esusu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/esusu-data-license.yml
created: '2026-07-17'
description: Esusu is a financial technology company that turns rent payments into credit history. Founded in 2018 by Abbey Wemimo and Samir Goel and headquartered in New York City, Esusu reports on-time rental payments to the three major credit bureaus (Equifax, TransUnion, and Experian) so renters can build and improve their credit scores. The platform serves renters, property owners and managers, employers, banks, and fintechs with rent reporting, credit building, rent relief, marketplace rewards, and income, identity, and SSN verification. For partners, Esusu offers embedded rent-reporting APIs, UI tools, and SDKs (behind a sandbox and self-service docs) so banks and fintechs can distribute rent reporting as a service. Backed by SoftBank Vision Fund 2 and Serena Ventures, Esusu reached a $1.2 billion valuation in 2025 and reports across millions of rental units in all 50 US states.
image: https://cdn.prod.website-files.com/68e4cb3f80596b64cbfc5505/68fb6891b669c716797f564a_Home.png
layout: provider
modified: '2026-07-19'
name: Esusu
nav: Providers
network: true
overview: 'Esusu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Fintech, Financial Services, and Credit.


  Esusu''s developer surface includes developer portal, support, engineering blog, and 16 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 22.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.26
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/esusu/esusu-2026-07-25T213644.png
security:
- kind: domain-security
  name: Esusu Domain Security
  slug: esusu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Esusu Vulnerability Disclosure
  slug: esusu-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: esusu
tags:
- Company
- Enterprise
- Fintech
- Financial Services
- Credit
- Credit Building
- Rent Reporting
- Real Estate
- Identity Verification
- Income Verification
website: https://www.esusurent.com/
---
