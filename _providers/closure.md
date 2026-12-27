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
  type: Blog
  url: https://www.closure-intel.com/stories
- group: auth
  href: https://artifacts.apis.io/closure/security/closure-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/closure-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/closure/security/closure-trust-center.yml
  title: ''
  type: Compliance
  url: security/closure-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/closure/security/closure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/closure-domain-security.yml
- group: auth
  title: Trust Center
  type: TrustCenter
  url: https://trust.closure-intel.com/
- group: company
  title: ''
  type: Website
  url: https://www.closure-intel.com/
- group: other
  href: https://artifacts.apis.io/closure/compliance/closure-compliance.yml
  title: ''
  type: Attestations
  url: compliance/closure-compliance.yml
created: '2026-07-17'
description: Closure (Closure Intelligence, Inc.) builds an AI-powered digital analyst platform for law enforcement agencies that securely transcribes, translates, searches, organizes, and analyzes case evidence — jail communications, warrant returns, and large multi-lingual case files — to help investigators overcome evidence overload and resolve homicides and cold cases. The platform runs under a zero-access security model with SOC 2 Type II, CJIS, and HIPAA compliance. Backed by CRV. No public API or developer program is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/closure.png
layout: provider
modified: '2026-10-06'
name: Closure
nav: Providers
network: true
overview: 'Closure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Law Enforcement, Public Safety, and Evidence Analysis.


  Closure''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 13.3
      score: 8.4
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.94
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/closure/closure-2026-10-11T184339.png
security:
- kind: domain-security
  name: Closure Domain Security
  slug: closure-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Closure Trust Center
  slug: closure-trust-center
  summary_line: SOC 2 Type II, CJIS, HIPAA
slug: closure
tags:
- Company
- Artificial Intelligence
- Law Enforcement
- Public Safety
- Evidence Analysis
- GovTech
- Security
- Compliance
website: https://www.closure-intel.com/
---
