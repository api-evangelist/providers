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
  href: https://artifacts.apis.io/nordangliaeducation/well-known/nordangliaeducation-nordangliaeducation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordangliaeducation-nordangliaeducation-security.txt
- group: auth
  href: https://artifacts.apis.io/nordangliaeducation/security/nordangliaeducation-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nordangliaeducation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nordangliaeducation/well-known/nordangliaeducation-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordangliaeducation-www-security.txt
- group: auth
  href: https://artifacts.apis.io/nordangliaeducation/well-known/nordangliaeducation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nordangliaeducation-security.txt
- group: agent
  href: https://artifacts.apis.io/nordangliaeducation/well-known/nordangliaeducation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nordangliaeducation-well-known.yml
- group: other
  href: https://artifacts.apis.io/nordangliaeducation/hosts/nordangliaeducation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nordangliaeducation-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nordangliaeducation.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nordangliaeducation.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nordangliaeducation.com/news
- group: auth
  href: https://artifacts.apis.io/nordangliaeducation/security/nordangliaeducation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nordangliaeducation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nordangliaeducation/security/nordangliaeducation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nordangliaeducation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nordangliaeducation.com
coverage:
  checked: '2026-12-14'
  detail: The Nord Anglia Education website provides no developer portal or API documentation.
  evidence:
  - status: 200
    url: https://www.nordangliaeducation.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Nord Anglia Education is a global network of premium international schools offering high‑quality education from early years to pre‑university, with a focus on academic excellence, wellbeing, and cultural experiences. The organisation operates schools across Europe, the Americas, Asia, and the Middle East, providing curricula such as the International Baccalaureate and IGCSE, alongside university and career counselling, boarding options, and a strong emphasis on creativity, diversity, and community impact.
image: https://www.nordangliaeducation.com/-/media/corporate/social-media/default-image-opengraph.png?rev=253eda5bd2c04136a3c08fc966555015&hash=FBEE15FCCF94F378DBA812D19B7BB2D3
layout: provider
modified: '2026-12-14'
name: Nordangliaeducation
nav: Providers
network: true
overview: Nordangliaeducation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, International, Schools, and Boarding.
random_paper: 11
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 18.4
      score: 21.3
      weight: 0.15
    base: 10.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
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
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nordangliaeducation Domain Security
  slug: nordangliaeducation-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nordangliaeducation Vulnerability Disclosure
  slug: nordangliaeducation-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nordangliaeducation
tags:
- Company
- Education
- International
- Schools
- Boarding
website: https://nordangliaeducation.com
---
