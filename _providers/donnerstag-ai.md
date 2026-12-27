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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.donnerstag.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.donnerstag.ai/resources/blog
- group: other
  title: ''
  type: Whitepapers
  url: https://www.donnerstag.ai/resources/whitepapers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.donnerstag.ai/privacy
- group: auth
  href: https://artifacts.apis.io/donnerstag-ai/security/donnerstag-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/donnerstag-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.donnerstag.ai/trust
- group: auth
  href: https://artifacts.apis.io/donnerstag-ai/security/donnerstag-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donnerstag-ai-domain-security.yml
- group: operate
  title: ''
  type: Contact
  url: https://147471513.hs-sites-eu1.com/en/book-a-meeting
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/donnerstag-ai
- group: other
  title: ''
  type: Imprint
  url: https://www.donnerstag.ai/imprint
- group: other
  href: https://artifacts.apis.io/donnerstag-ai/privacy/donnerstag-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/donnerstag-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/donnerstag-ai/compliance/donnerstag-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/donnerstag-ai-compliance.yml
created: '2026-07-17'
description: Donnerstag.ai (Donnerstag.ai Technologies GmbH) is a Frankfurt-based enterprise fintech building an AI Reconciliation Layer for enterprise finance. Its platform automates financial reconciliation at the line-item level across accounts payable, accounts receivable, bank, and intercompany flows, adapting to each customer's systems, data sources, workflows, and roles. The stated goal is 100% line-item coverage at T+0 so the financial close becomes a confirmation rather than a month-end scramble, with an immutable audit trail for GoBD, IFRS, SOX, and BEPS. The company serves logistics, payment service providers, retail and e-commerce, manufacturing, human resources, and construction, is EU-hosted in Frankfurt, and is founded by Barbaros Ozbugutu and Volkan Ozkan and backed by Speedinvest. As a solution-and-services provider it exposes no public developer API, SDK, or docs.
image: https://framerusercontent.com/images/iAFSOvcJWm86sIBCSWs4r44RdvY.png
layout: provider
modified: '2026-07-18'
name: Donnerstag Ai
nav: Providers
network: true
overview: 'Donnerstag Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Reconciliation, Enterprise Finance, and Financial Automation.


  Donnerstag Ai''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 19.5
      score: 10.0
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/donnerstag-ai/donnerstag-ai-2026-07-25T212254.png
security:
- kind: domain-security
  name: Donnerstag Ai Domain Security
  slug: donnerstag-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Donnerstag Ai Trust Center
  slug: donnerstag-ai-trust-center
  summary_line: ISO 27001
slug: donnerstag-ai
tags:
- Company
- Fintech
- Reconciliation
- Enterprise Finance
- Financial Automation
- Accounts Payable
- Accounts Receivable
- Artificial Intelligence
- Payments
- Germany
website: https://www.donnerstag.ai/
---
