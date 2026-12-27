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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://getbuilt.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://getbuilt.com/news/feed/
- group: company
  title: ''
  type: Website
  url: https://getbuilt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.getbuilt.com/
- group: operate
  title: ''
  type: Support
  url: https://help.getbuilt.com/
- group: start
  title: ''
  type: Login
  url: https://id.getbuilt.com/
- group: company
  title: ''
  type: Blog
  url: https://getbuilt.com/news
- group: build
  title: ''
  type: Integrations
  url: https://getbuilt.com/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.getbuilt.com/docs/product-release-updates.md
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getbuilt.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbuilt.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbuilt.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getbuilt.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getbuilt.com/
- group: auth
  href: https://artifacts.apis.io/built/security/built-trust-center.yml
  title: Built Trust Center (artifact)
  type: TrustCenter
  url: security/built-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/built/llms/built-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/built-llms.txt
- group: agent
  href: https://artifacts.apis.io/built/well-known/built-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/built-well-known.yml
- group: other
  href: https://artifacts.apis.io/built/well-known/built-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/built-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/built/security/built-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/built-domain-security.yml
- group: other
  href: https://artifacts.apis.io/built/privacy/built-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/built-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/built/compliance/built-compliance.yml
  title: ''
  type: Attestations
  url: compliance/built-compliance.yml
created: '2026-07-17'
description: Built (Built Technologies) is an AI-powered real estate and construction finance platform that connects capital and information across the construction lending ecosystem. It serves banks, credit unions, private credit firms, owners, developers, and general contractors with construction loan administration, deal origination and underwriting, project financials, invoice and lien-waiver management, compliance tracking, and payments. Founded over a decade ago and headquartered in Nashville and New York, Built operates on one of the largest connected datasets in real estate finance and integrates with Procore, Sage Intacct, Yardi, QuickBooks, Encompass, nCino, and DocuSign. It is backed by Fifth Wall and Index Ventures. This profile was enriched from Built's public developer and trust surfaces; Built publishes an integrations directory, identity/SSO, a status page, and a trust center, but does not expose a public REST API or OpenAPI.
image: https://getbuilt.com/wp-content/uploads/2024/10/built-red-white-logo.svg
layout: provider
modified: '2026-10-06'
name: Built
nav: Providers
network: true
overview: 'Built is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction Technology, Construction Finance, Real Estate Finance, and Fintech.


  Built''s developer surface includes engineering blog, documentation, support, changelog, and 17 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/built/built-2026-07-25T204100.png
security:
- kind: domain-security
  name: Built Domain Security
  slug: built-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Built Trust Center
  slug: built-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, NIST CSF, CCPA
slug: built
tags:
- Company
- Construction Technology
- Construction Finance
- Real Estate Finance
- Fintech
- Lending
- Payments
- Loan Administration
- Compliance
website: https://getbuilt.com/
---
