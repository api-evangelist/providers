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
  url: https://www.intego.com/?sr=1
- group: company
  title: ''
  type: Blog
  url: https://www.intego.com/mac-security-blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.intego.com/buynow
- group: operate
  title: ''
  type: Support
  url: https://integosupport.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intego.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intego.com/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://www.intego.com/compliance-hub
- group: auth
  href: https://artifacts.apis.io/intego/security/intego-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intego-trust-center.yml
- group: design
  href: https://artifacts.apis.io/intego/conformance/intego-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intego-conformance.yml
- group: auth
  href: https://artifacts.apis.io/intego/security/intego-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intego-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/intego/terms/intego-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intego-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intego/privacy/intego-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intego-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intego/compliance/intego-compliance.yml
  title: ''
  type: Attestations
  url: compliance/intego-compliance.yml
- group: other
  href: https://artifacts.apis.io/intego/eligibility/intego-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intego-eligibility.yml
created: '2026-07-17'
description: Intego is a consumer cybersecurity company with more than 25 years of Mac and Windows protection, headquartered in France (Intego S.A.). Its flagship Intego ONE suite bundles antivirus with real-time threat detection, a network firewall, the SmartClean disk-cleanup and performance optimizer, and Intego VPN for encrypted private browsing, sold as separate macOS and Windows product lines. Intego also runs The Mac Security Blog, a long-running source of Apple and macOS security reporting. The company publishes a Compliance Hub for procurement and vendor-security reviews and holds an active ISO/IEC 27001:2022 information-security certification. Intego is a consumer software vendor and does not currently publish a public developer API, SDK, or developer portal; this profile was surfaced as a Bessemer Venture Partners portfolio lead and enriched with its public identity, security, and compliance surface.
image: https://prod-assets-cms.intego.com/photos/ig/homepage/homepage-hero-desktop@2x.png
layout: provider
modified: '2026-07-19'
name: Intego
nav: Providers
network: true
overview: 'Intego is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Cybersecurity, Antivirus, and Security.


  Intego''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 19.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.61
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 19.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intego/intego-2026-07-25T222644.png
security:
- kind: domain-security
  name: Intego Domain Security
  slug: intego-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Intego Trust Center
  slug: intego-trust-center
  summary_line: ISO/IEC 27001:2022
slug: intego
tags:
- Company
- Consumer
- Cybersecurity
- Antivirus
- Security
- Endpoint Security
- VPN
- Privacy
- Mac
- macOS
website: https://www.intego.com/?sr=1
---
