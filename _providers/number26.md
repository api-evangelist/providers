---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://xs2a.tech26.de/v1/berlin-group/v1
  baseurl_source: declared
  description: The default API from Number26 — 9 operation(s) for default.
  name: Number26 Default API
  slug: number26-default-api
artifact_total: 5
collections:
- collection_type: open
  name: XS2A_N26 default API
  slug: open-number26-default-api
common:
- group: auth
  href: https://artifacts.apis.io/number26/security/number26-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/number26-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://n26.com/en-eu
- group: company
  title: ''
  type: Blog
  url: https://n26.com/en-eu/blog
- group: operate
  title: ''
  type: Support
  url: https://support.n26.com/en-eu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.n26.com/legal/06+EU/03+Privacy%20Policy/en/01privacy-policy-en.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://n26.com/en-eu/legal-documents
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/n26
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/n26/psd2-tpp-docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/n26/psd2-tpp-docs
- group: build
  title: ''
  type: Postman
  url: https://github.com/n26/psd2-tpp-docs/tree/master/doc/assets/postman
- group: auth
  href: https://artifacts.apis.io/number26/authentication/number26-xs2a-authentication.yml
  title: ''
  type: Authentication
  url: authentication/number26-xs2a-authentication.yml
- group: design
  href: https://artifacts.apis.io/number26/conventions/number26-conventions.yml
  title: ''
  type: Conventions
  url: conventions/number26-conventions.yml
- group: design
  href: https://artifacts.apis.io/number26/errors/number26-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/number26-problem-types.yml
- group: design
  href: https://artifacts.apis.io/number26/data-model/number26-data-model.yml
  title: ''
  type: DataModel
  url: data-model/number26-data-model.yml
- group: design
  href: https://artifacts.apis.io/number26/conformance/number26-conformance.yml
  title: ''
  type: Conformance
  url: conformance/number26-conformance.yml
- group: design
  href: https://artifacts.apis.io/number26/lifecycle/number26-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/number26-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/number26/lifecycle/number26-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/number26-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/number26/mcp/number26-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/number26-mcp.yml
- group: other
  href: https://artifacts.apis.io/number26/overlays/number26-xs2a-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/number26-xs2a-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/number26/llms/number26-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/number26-llms.txt
- group: other
  href: https://artifacts.apis.io/number26/privacy/number26-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/number26-privacy-policy.yml
created: '2026-07-17'
description: Number26 — trading as N26 (legally N26 GmbH) — is a German licensed digital bank offering 100% mobile banking to more than 8 million customers across 24 European markets. Founded in Berlin in 2013 and holding a full banking licence from Germany's Federal Financial Supervisory Authority (BaFin), N26 provides current accounts with virtual and physical Mastercard debit cards, instant savings with variable interest, in-app stock/ETF and cryptocurrency investing, real-time spending insights, sub-accounts (Spaces), and travel features such as foreign-exchange and insurance, across a free tier and paid Smart, Go, and Metal plans plus matching business accounts. N26 is a consumer neobank and does not publish a public developer API, developer portal, or API documentation; this API Evangelist profile tracks the company's public web presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/number26.png
layout: provider
modified: '2026-07-20'
name: Number26
nav: Providers
network: true
overview: 'Number26 publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Default API. Tagged areas include Company, Fintech, Banking, Neobank, and Mobile Banking.


  The Number26 catalog on APIs.io includes 1 Spectral governance ruleset.


  Number26''s developer surface includes engineering blog, support, documentation, API reference, authentication, and 16 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Number26 API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: number26-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 20.4
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 50.4
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 36.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/number26/number26-2026-08-07T185726.png
security:
- kind: authentication
  name: Number26 Xs2A Authentication
  slug: number26-xs2a-authentication
  summary_line: http/mutualTLS · 2 schemes
- kind: domain-security
  name: Number26 Domain Security
  slug: number26-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: number26
tags:
- Company
- Fintech
- Banking
- Neobank
- Mobile Banking
- Payments
- Europe
- Germany
website: https://n26.com/en-eu
---
