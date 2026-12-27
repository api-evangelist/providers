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
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/takident-com/well-known/takident-com-takident-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/takident-com-takident-security.txt
- group: auth
  href: https://artifacts.apis.io/takident-com/security/takident-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/takident-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/takident-com/llms/takident-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/takident-com-llms.txt
- group: other
  href: https://artifacts.apis.io/takident-com/a2a/takident-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/takident-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/takident-com/well-known/takident-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/takident-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/takident-com/well-known/takident-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/takident-com-security.txt
- group: agent
  href: https://artifacts.apis.io/takident-com/well-known/takident-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/takident-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/takident-com/hosts/takident-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/takident-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/takident-com/vendors/takident-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/takident-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.takident.com/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.takident.com/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.takident.com/en/blog
- group: auth
  href: https://artifacts.apis.io/takident-com/security/takident-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/takident-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/takident-com/security/takident-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/takident-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://takident.com/
coverage:
  checked: '2026-11-26'
  detail: Taki Dent is a dental clinic offering services and does not provide a developer API.
  evidence:
  - status: 200
    url: https://takident.com/
  reason: tenant-only
  state: none
created: '2026-11-26'
description: Taki Dent is an award‑winning dental clinic based in Antalya, Turkey, offering a comprehensive range of dental services including implants, All‑on‑4/6, veneers, crowns, whitening, and orthodontic treatments. The clinic combines modern technology with specialist‑led care, serving international patients with multilingual support and a focus on quality, safety, and patient satisfaction. Their team of experienced dentists provides personalized treatment plans in a state‑of‑the‑art facility.
image: https://www.takident.com/images/brand/og-default.jpg
layout: provider
modified: '2026-11-26'
name: Taki Dent
nav: Providers
network: true
overview: 'Taki Dent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Healthcare, Clinics, Turkey, and Cosmetic.


  Taki Dent''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.53
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 12.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Taki Dent Domain Security
  slug: takident-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Taki Dent Vulnerability Disclosure
  slug: takident-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: takident-com
tags:
- Dental
- Healthcare
- Clinics
- Turkey
- Cosmetic
website: https://takident.com/
---
