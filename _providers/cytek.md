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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/cytek/hosts/cytek-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cytek-hosts.yml
- group: other
  href: https://artifacts.apis.io/cytek/vendors/cytek-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cytek-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://cytek.com/support/
- group: start
  title: ''
  type: Login
  url: https://cytek.com/login/
- group: auth
  href: https://artifacts.apis.io/cytek/security/cytek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cytek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cytek.com/
- group: company
  title: ''
  type: Blog
  url: https://cytek.com/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cytek.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/cytek/privacy/cytek-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cytek-privacy-policy.yml
coverage:
  checked: '2026-10-22'
  detail: The Cytek website provides product information but no developer portal or API documentation.
  evidence:
  - status: 200
    url: https://cytek.com
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Cytek provides dental cybersecurity solutions, offering products such as Cytek Safeguard™, Secure Mail, Phishing protection, and Chat. Based in Tulsa, Oklahoma, they deliver risk analysis, penetration testing, HIPAA compliance services, and cybersecurity awareness training for dental and healthcare providers. Their platform includes secure portals for each product and a blog covering industry security topics.
image: https://cytek.com/wp-content/uploads/2022/07/cytek-logo-white-text.svg
layout: provider
modified: '2026-10-21'
name: Cytek
nav: Providers
network: true
overview: 'Cytek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Dental, Healthcare, and HIPAA.


  Cytek''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cytek/cytek-2026-11-03T130001.png
security:
- kind: domain-security
  name: Cytek Domain Security
  slug: cytek-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cytek
tags:
- Company
- Cybersecurity
- Dental
- Healthcare
- HIPAA
website: https://cytek.com/
---
