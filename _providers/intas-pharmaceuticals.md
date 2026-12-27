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
  href: https://artifacts.apis.io/intas-pharmaceuticals/security/intas-pharmaceuticals-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/intas-pharmaceuticals-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intas-pharmaceuticals/well-known/intas-pharmaceuticals-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intas-pharmaceuticals-security.txt
- group: agent
  href: https://artifacts.apis.io/intas-pharmaceuticals/well-known/intas-pharmaceuticals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intas-pharmaceuticals-well-known.yml
- group: other
  href: https://artifacts.apis.io/intas-pharmaceuticals/hosts/intas-pharmaceuticals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intas-pharmaceuticals-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intaspharma.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intaspharma.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.intaspharma.com/media
- group: auth
  href: https://artifacts.apis.io/intas-pharmaceuticals/security/intas-pharmaceuticals-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intas-pharmaceuticals-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intas-pharmaceuticals/security/intas-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intas-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intaspharma.com/
coverage:
  checked: '2026-12-04'
  detail: The provider's website renders content via JavaScript and does not expose any machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.intaspharma.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Intas Pharmaceuticals Ltd. is a global pharmaceutical company headquartered in Ahmedabad, India, offering a wide range of formulations including tablets, injectables, capsules, and advanced biologics. The company serves healthcare professionals in over 85 countries, focusing on research and development, manufacturing, and innovative drug delivery technologies. Its portfolio spans generic medicines, specialty products, and cutting‑edge biologics, supported by state‑of‑the‑art facilities and a commitment to quality, safety, and regulatory compliance.
layout: provider
modified: '2026-12-04'
name: Intas Pharmaceuticals
nav: Providers
network: true
overview: Intas Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Healthcare, India, and Manufacturing.
random_paper: 18
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    base: 7.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intas-pharmaceuticals/intas-pharmaceuticals-2026-12-08T220854.png
security:
- kind: domain-security
  name: Intas Pharmaceuticals Domain Security
  slug: intas-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Intas Pharmaceuticals Vulnerability Disclosure
  slug: intas-pharmaceuticals-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: intas-pharmaceuticals
tags:
- Company
- Pharmaceuticals
- Healthcare
- India
- Manufacturing
website: https://www.intaspharma.com/
---
