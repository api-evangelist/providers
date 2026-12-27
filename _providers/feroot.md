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
- group: company
  title: ''
  type: Website
  url: https://www.feroot.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://feroot.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://feroot.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feroot.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feroot.com/terms-of-use/
- group: start
  title: ''
  type: Login
  url: https://app.feroot.com/
- group: agent
  href: https://artifacts.apis.io/feroot/llms/feroot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feroot-llms.txt
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.feroot.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.feroot.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.feroot.com/
- group: design
  href: https://artifacts.apis.io/feroot/lifecycle/feroot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/feroot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/feroot/conformance/feroot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feroot-conformance.yml
- group: auth
  href: https://artifacts.apis.io/feroot/security/feroot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feroot-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/feroot/terms/feroot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/feroot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/feroot/privacy/feroot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/feroot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/feroot/compliance/feroot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/feroot-compliance.yml
- group: other
  href: https://artifacts.apis.io/feroot/eligibility/feroot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/feroot-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/feroot/data-license/feroot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/feroot-data-license.yml
created: '2026-07-17'
description: Feroot Security is a Toronto-based cybersecurity company providing AI-powered client-side (browser) security and compliance automation for websites and mobile apps. Its platform gives organizations visibility into the third-party JavaScript, trackers, cookies, and data flows running in the browser, and automates compliance with PCI DSS 4.0.1 (requirements 6.4.3 script inventory and 11.6.1 tamper detection), HIPAA, GDPR, CCPA/CPRA, and 50+ global regulations. Products include DXComply (privacy compliance and consent auditing), PaymentGuard (PCI DSS 4.0.1 automation for payment pages), and DXSecure (real-time client-side script security against formjacking, Magecart, and data exfiltration). Feroot is SOC 2 Type 2 certified and a PCI Security Standards Council Associate Member. Backed by Y Combinator, True Ventures, Haystack, and Stonemill Ventures.
image: https://www.feroot.com/wp-content/uploads/2025/11/cropped-favicon-feroot-270x270.png
layout: provider
modified: '2026-07-19'
name: Feroot
nav: Providers
network: true
overview: 'Feroot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Client-Side Security, Application Security, and Compliance.


  Feroot''s developer surface includes pricing, engineering blog, and 16 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.72
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/feroot/feroot-2026-07-25T214344.png
security:
- kind: domain-security
  name: Feroot Domain Security
  slug: feroot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Feroot Trust Center
  slug: feroot-trust-center
  summary_line: SOC 2 Type 2, PCI Security Standards Council Associate Member
slug: feroot
tags:
- Company
- Security
- Client-Side Security
- Application Security
- Compliance
- PCI DSS
- Privacy
- JavaScript Security
website: https://www.feroot.com/
---
