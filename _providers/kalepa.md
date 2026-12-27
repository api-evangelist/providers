---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
- group: company
  title: ''
  type: Website
  url: https://kalepa.com/
- group: company
  title: ''
  type: Blog
  url: https://kalepa.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://kalepa.com/newsroom
- group: company
  title: ''
  type: About
  url: https://kalepa.com/company
- group: other
  title: ''
  type: CaseStudies
  url: https://kalepa.com/case-studies
- group: other
  title: ''
  type: Events
  url: https://kalepa.com/events
- group: company
  title: ''
  type: Careers
  url: https://kalepa.com/careers
- group: other
  title: ''
  type: Sitemap
  url: https://kalepa.com/sitemap.xml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kalepa.com/
- group: design
  href: https://artifacts.apis.io/kalepa/lifecycle/kalepa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kalepa-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://kalepa.com/security
- group: auth
  href: https://artifacts.apis.io/kalepa/security/kalepa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kalepa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kalepa/security/kalepa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kalepa-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://kalepa.com/solutions/for-it-ai-leaders
- group: design
  href: https://artifacts.apis.io/kalepa/conformance/kalepa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kalepa-conformance.yml
- group: build
  href: https://artifacts.apis.io/kalepa/packages/kalepa-packages.yml
  title: ''
  type: Packages
  url: packages/kalepa-packages.yml
- group: agent
  href: https://artifacts.apis.io/kalepa/llms/kalepa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kalepa-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kalepa.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://kalepa.com/book-a-demo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kalepa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kalepa
- group: other
  href: https://artifacts.apis.io/kalepa/privacy/kalepa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kalepa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kalepa/compliance/kalepa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kalepa-compliance.yml
created: '2026-07-25'
description: 'Kalepa is a New York–headquartered insurtech founded in 2018 by Paul Monasterio and Daniel Hillman that builds Copilot, an AI underwriting workbench sold to commercial property and casualty carriers, MGAs, mutuals and brokers in its home market of the United States. Copilot covers the commercial underwriting workflow end to end — submission ingestion out of broker email and document packages (ACORD forms, statements of value, loss runs, supplemental applications), clearance and sanctions screening, triage by bindability and profitability, risk analysis, rating, quote and bind document generation, and portfolio management. Its API posture is partner-gated and there is no public API. Kalepa publishes no developer portal — developer.kalepa.com, developers.kalepa.com and docs.kalepa.com do not resolve, and /developers, /api, /developer, /partners and /integrations on kalepa.com all return 404. A production API host does exist at api.kalepa.com and a "Kalepa API" component is monitored
  on the company status page, but every documentation path on it returns 404 and the application at copilot.kalepa.com redirects to api.kalepa.com/auth/login, so the only integration surface is behind a customer login negotiated in a commercial deal. The only technical posture Kalepa publishes sits on its For IT/AI Leaders page — an "API-first platform" claim, a 4-6 week production deployment, and SOC 2 Type II, the single certification named anywhere on the site. Its open source is real but unrelated to the product API: two PyPI packages (safe-init, marshmallow-fastoneofschema) and 24 Terraform modules in the public HashiCorp registry, all infrastructure tooling rather than client SDKs. ACORD appears only as an ingested document format, not as an implemented data standard — no ACORD XML, AL3, NGDS, IVANS download, Applied Epic or Vertafore integration is documented anywhere on the public site. Kalepa is a clean example of the US insurance seam: no federal regulator, no open-insurance mandate,
  and therefore nothing forcing a vendor in the underwriting layer to expose anything publicly.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Kalepa
nav: Providers
network: true
overview: 'Kalepa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United States, Insurtech, Underwriting, and Property and Casualty.


  Kalepa''s developer surface includes engineering blog, signup flow, and 21 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 16.6
      score: 24.1
      weight: 0.15
    base: 17.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kalepa/kalepa-2026-07-25T223430.png
security:
- kind: domain-security
  name: Kalepa Domain Security
  slug: kalepa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kalepa Vulnerability Disclosure
  slug: kalepa-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kalepa
tags:
- Insurance
- United States
- Insurtech
- Underwriting
- Property and Casualty
- Commercial Insurance
- Artificial Intelligence
- ACORD
website: https://kalepa.com/
---
