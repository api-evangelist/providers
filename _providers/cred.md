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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/cred/security/cred-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cred-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cred/security/cred-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cred-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cred/security/cred-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cred-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cred.club/
- group: company
  title: ''
  type: Engineering Blog
  url: https://engineering.cred.club/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/CRED-CLUB
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cred-club
- group: company
  title: ''
  type: Careers
  url: https://careers.cred.club/
- group: company
  title: ''
  type: Partnerships
  url: https://cred.club/partner-with-us
- group: company
  title: ''
  type: Blog
  url: https://engineering.cred.club/feed
- group: other
  href: https://artifacts.apis.io/cred/compliance/cred-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cred-compliance.yml
created: '2026-05-23'
description: CRED is an Indian consumer fintech that started with premium credit-card bill payments and rewards and has expanded into peer-to-peer payments (Scan & Pay, Tap to Pay, RuPay credit card on UPI), short-term credit (CRED Cash, CRED Mint), wealth (CRED Money), e-commerce (CRED Store), and travel. CRED's surface area is overwhelmingly consumer-app and the company does not publish a public, self-service developer portal. Its engineering organisation contributes to the broader ecosystem via the engineering.cred.club tech blog and open-source repositories under the CRED-CLUB GitHub org. B2B integrations (merchant acceptance, issuer partnerships, etc.) are negotiated directly with the partnerships team.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cred.png
layout: provider
modified: '2026-05-23'
name: CRED
nav: Providers
network: true
overview: 'CRED is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer Fintech, Credit Cards, Bill Payments, Rewards, and UPI.


  CRED''s developer surface includes GitHub presence, engineering blog, and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 19.5
      score: 17.5
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.43
  coverage:
    artifact_dirs: 7
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cred/cred-2026-06-20T175222.png
security:
- kind: domain-security
  name: CRED Domain Security
  slug: cred-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CRED Vulnerability Disclosure
  slug: cred-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: CRED Trust Center
  slug: cred-trust-center
  summary_line: ISO 27001, PCI DSS
slug: cred
tags:
- Consumer Fintech
- Credit Cards
- Bill Payments
- Rewards
- UPI
- Lending
- India
website: https://cred.club/
---
