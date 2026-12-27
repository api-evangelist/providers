---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
collections:
- collection_type: open
  name: API Collection
  slug: open-defense-information-system-for-security
common:
- group: commercial
  href: https://artifacts.apis.io/defense-information-system-for-security/plans/defense-information-system-for-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defense-information-system-for-security-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defense-information-system-for-security/rate-limits/defense-information-system-for-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defense-information-system-for-security-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defense-information-system-for-security/finops/defense-information-system-for-security-finops.yml
  title: ''
  type: FinOps
  url: finops/defense-information-system-for-security-finops.yml
- group: auth
  href: https://artifacts.apis.io/defense-information-system-for-security/security/defense-information-system-for-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defense-information-system-for-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dcsa.mil/Systems-Applications/Defense-Information-System-for-Security-DISS
- group: docs
  title: ''
  type: Documentation
  url: https://www.dcsa.mil/Systems-Applications/Defense-Information-System-for-Security-DISS
- group: company
  title: ''
  type: News
  url: https://www.dcsa.mil/News/
- group: other
  title: ''
  type: Parent Agency
  url: https://www.dcsa.mil
- group: agent
  href: https://artifacts.apis.io/defense-information-system-for-security/llms/defense-information-system-for-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defense-information-system-for-security-llms.txt
created: '2024-12-03'
description: The Defense Information System for Security (DISS) is the enterprise-wide Department of Defense system of record for personnel security, suitability, and credentialing management for military, civilian, and contractor personnel. Operated by the Defense Counterintelligence and Security Agency (DCSA), DISS replaced the Joint Personnel Adjudication System (JPAS) as the system of record on March 31, 2021. DISS is restricted to authorized DoD and federal users and contractor security officers; it does not expose a public developer API.
finops:
- has_sources: false
  method: generated
  name: Defense Information System for Security Finops
  primary_unit: ''
  service_category: API
  slug: defense-information-system-for-security-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defense-information-system-for-security.png
layout: provider
modified: '2026-09-07'
name: Defense Information System for Security
nav: Providers
network: true
overview: 'Defense Information System for Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Defense, Department of Defense, DCSA, and Personnel Security.


  Defense Information System for Security''s developer surface includes documentation, product news, and 7 more developer resources.'
plans:
- name: Defense Information System for Security Plans Pricing
  plan_count: 0
  slug: defense-information-system-for-security-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Defense Information System for Security Rate Limits
  slug: defense-information-system-for-security-rate-limits
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 6.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defense-information-system-for-security/defense-information-system-for-security-2026-06-20T175833.png
security:
- kind: domain-security
  name: Defense Information System for Security Domain Security
  slug: defense-information-system-for-security-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: defense-information-system-for-security
tags:
- Federal Government
- Defense
- Department of Defense
- DCSA
- Personnel Security
- Suitability
- Credentialing
- Security Clearance
- System of Record
website: https://www.dcsa.mil/Systems-Applications/Defense-Information-System-for-Security-DISS
---
