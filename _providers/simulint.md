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
  href: https://artifacts.apis.io/simulint/hosts/simulint-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simulint-hosts.yml
- group: other
  href: https://artifacts.apis.io/simulint/vendors/simulint-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simulint-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simulint.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simulint.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/simulint/security/simulint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simulint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simulint.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.simulint.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Simulint provides unified cybersecurity and IT services tailored for small and midsize businesses. Their BlueSphere platform offers cloud‑first security, AI governance, incident response, compliance assessments (CMMC, SOC2), and managed IT procurement. Simulint emphasizes transparent pricing, 24/7 support, and integrated solutions spanning threat detection, penetration testing, and third‑party risk management, aiming to close security gaps for modern SMBs.
image: https://cdn.prod.website-files.com/682364a25a412a1001651129/698b46b236f10c1f06ab845c_Web%20graphic%20simulint.png
layout: provider
modified: '2026-12-21'
name: Simulint
nav: Providers
network: true
overview: Simulint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, IT Services, Small Business, Cloud, and Managed Service.
random_paper: 5
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Simulint Domain Security
  slug: simulint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simulint
tags:
- Cybersecurity
- IT Services
- Small Business
- Cloud
- Managed Service
website: https://www.simulint.com
---
