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
    dns_aid_index: true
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
  score: 2.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.networksolutions.com/press
- group: company
  title: ''
  type: BlogRSS
  url: https://www.networksolutions.com/press/?feed=rss2
- group: auth
  href: https://artifacts.apis.io/network-solutions/security/network-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/network-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.networksolutions.com/
- group: operate
  title: ''
  type: Support
  url: https://www.networksolutions.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.networksolutions.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.newfold.com/TermsOfUse.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newfold.com/privacy-center
- group: other
  href: https://artifacts.apis.io/network-solutions/privacy/network-solutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/network-solutions-privacy-policy.yml
created: '2026-07-17'
description: Network Solutions is one of the original ICANN-accredited domain registrars, founded in 1979 and operator of the .com, .net and .org registries under the InterNIC/NSF cooperative agreement through the 1990s. Today it is a consumer and small-business web-services brand of Newfold Digital, selling domain registration and transfers, WHOIS lookup, shared and WordPress web hosting, SSL/TLS certificates, professional email, a website builder, and online marketing services. It operates a domain reseller program (via ResellerClub) and an affiliate program, but does not publish a public developer API, developer portal, or OpenAPI documentation for third-party integration; the reseller and affiliate channels are the only programmatic-adjacent surfaces.
image: https://www.networksolutions.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Network Solutions
nav: Providers
network: true
overview: 'Network Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Domains, Domain Registration, Domain Registrar, and Web Hosting.


  Network Solutions'' developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/network-solutions/network-solutions-2026-08-07T185016.png
security:
- kind: domain-security
  name: Network Solutions Domain Security
  slug: network-solutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: network-solutions
tags:
- Company
- Domains
- Domain Registration
- Domain Registrar
- Web Hosting
- SSL Certificates
- Email
- Website Builder
- Newfold Digital
website: https://www.networksolutions.com/
---
