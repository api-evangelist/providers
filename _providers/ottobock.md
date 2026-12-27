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
  href: https://artifacts.apis.io/ottobock/well-known/ottobock-ottobock-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ottobock-ottobock-security.txt
- group: auth
  title: ''
  type: Security
  url: https://corporate.ottobock.com/en/contact-us
- group: auth
  href: https://artifacts.apis.io/ottobock/well-known/ottobock-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ottobock-www-security.txt
- group: auth
  href: https://artifacts.apis.io/ottobock/well-known/ottobock-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ottobock-security.txt
- group: auth
  href: https://artifacts.apis.io/ottobock/well-known/ottobock-corporate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ottobock-corporate-security.txt
- group: agent
  href: https://artifacts.apis.io/ottobock/well-known/ottobock-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ottobock-well-known.yml
- group: other
  href: https://artifacts.apis.io/ottobock/hosts/ottobock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ottobock-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ottobock.com/de-de/nutzungsbedingungen
- group: operate
  title: ''
  type: Support
  url: https://support.ottobock.com/sp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ottobock.com/th-ea/Privacy-policy
- group: auth
  href: https://artifacts.apis.io/ottobock/security/ottobock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ottobock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ottobock/security/ottobock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ottobock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ottobock.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.ottobock.com/api/mcp
  - status: 200
    url: https://ottobock.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Ottobock is a global medical technology company founded in Germany in 1919, specializing in prosthetics, orthotics, and mobility solutions. Headquartered in Austin, TX for North America, it develops advanced biomechanical devices such as the C‑Leg, Genium, and Speedhand to improve quality of life for individuals with mobility challenges. The company emphasizes innovation, AI‑driven design, and community initiatives, supporting adaptive sports and patient empowerment worldwide.
image: https://images.ctfassets.net/8ks1shyq5m87/6OhXHhoTWszxqiQKjUGyWG/a7410f36fc22b8dcfcf6dc9cfb4775e6/5261956.jpg
layout: provider
modified: '2026-12-17'
name: Ottobock
nav: Providers
network: true
overview: 'Ottobock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Technology, Prosthetics, Orthotics, and Mobility.


  Ottobock''s developer surface includes support and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 11.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ottobock Domain Security
  slug: ottobock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ottobock Vulnerability Disclosure
  slug: ottobock-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ottobock
tags:
- Company
- Medical Technology
- Prosthetics
- Orthotics
- Mobility
website: https://ottobock.com
---
