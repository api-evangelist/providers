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
  title: ''
  type: Compliance
  url: https://www.ring.md/security
- group: auth
  href: https://artifacts.apis.io/ringmd/security/ringmd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ringmd-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/ringmd/hosts/ringmd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ringmd-hosts.yml
- group: other
  href: https://artifacts.apis.io/ringmd/vendors/ringmd-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ringmd-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ring.md/security
- group: auth
  href: https://artifacts.apis.io/ringmd/security/ringmd-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ringmd-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ringmd/security/ringmd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ringmd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ring.md
- group: company
  title: ''
  type: Blog
  url: https://www.ring.md/blog
- group: start
  title: ''
  type: Login
  url: https://app.ring.md/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ring.md/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ring.md/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ringmd
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ring.md/privacy
coverage:
  checked: '2026-12-23'
  detail: RingMD sells its telemedicine and 988 crisis platforms to governments through a contact-sales process; www.ring.md links no developer docs or API reference (/developers and /api return 404), app.ring.md is only the customer login, and its GitHub org holds forks plus a FedRAMP public-artifacts repo, no API contract.
  evidence:
  - status: 200
    url: https://www.ring.md
  - status: 404
    url: https://www.ring.md/developers
  - status: 404
    url: https://www.ring.md/api
  - status: 200
    url: https://app.ring.md/
  - status: 200
    url: https://github.com/ringmd
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: RingMD (RingMD USA Inc., Charleston, SC; Y Combinator-backed) sells turnkey telemedicine for governments and healthcare institutions -- video visits, clinical notes with e-prescription, statewide 988 crisis platforms connecting 988, 911 and mobile teams, and AI tools for care navigation. RingMD Telemedicine is FedRAMP Certified (Moderate, Rev5) and markets HIPAA and FISMA compliance. It publishes no public API, developer portal or SDK; deployments are sold through a contact-sales process.
layout: provider
modified: '2026-12-23'
name: RingMD
nav: Providers
network: true
overview: 'RingMD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telehealth, Healthcare, Government, and Crisis Response.


  RingMD''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RingMD Domain Security
  slug: ringmd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RingMD Vulnerability Disclosure
  slug: ringmd-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: RingMD Trust Center
  slug: ringmd-trust-center
  summary_line: HIPAA, FedRAMP, FISMA
slug: ringmd
tags:
- Company
- Telehealth
- Healthcare
- Government
- Crisis Response
- FedRAMP
website: https://www.ring.md
---
