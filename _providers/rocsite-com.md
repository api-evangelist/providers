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
  href: https://artifacts.apis.io/rocsite-com/security/rocsite-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rocsite-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rocsite-com/well-known/rocsite-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rocsite-com-security.txt
- group: agent
  href: https://artifacts.apis.io/rocsite-com/well-known/rocsite-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rocsite-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rocsite-com/hosts/rocsite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rocsite-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rocsite-com/vendors/rocsite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rocsite-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://rocsite.com/trust/
- group: start
  title: ''
  type: SignUp
  url: https://rocsite.com/signup/
- group: company
  title: ''
  type: Newsroom
  url: https://rocsite.com/media/the-memory.mp4
- group: auth
  href: https://artifacts.apis.io/rocsite-com/security/rocsite-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rocsite-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rocsite-com/security/rocsite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocsite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rocsite.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rocsite.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rocsite.com/terms/
- group: operate
  title: ''
  type: Contact
  url: https://rocsite.com/contact/
coverage:
  checked: '2026-11-23'
  detail: The site provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://rocsite.com/
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: RocSite, Inc. provides a living record platform for companies, enabling secure, verifiable storage of corporate data, research, and AI-driven tools. Operating since 2018 and incorporated in Delaware, RocSite offers products such as The Memory, AI Governor, and Caliper, supporting FDA pre‑submissions and adversarial pharmacovigilance. The platform emphasizes independent validation, cryptographic signing, and transparent documentation, serving both research and commercial partners.
layout: provider
modified: '2026-11-23'
name: RocSite, Inc
nav: Providers
network: true
overview: 'RocSite, Inc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Finance, Legal, Enterprise, and Pharma.


  RocSite, Inc''s developer surface includes signup flow and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 12.1
      score: 20.4
      weight: 0.15
    base: 13.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 15.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RocSite, Inc Domain Security
  slug: rocsite-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: RocSite, Inc Vulnerability Disclosure
  slug: rocsite-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rocsite-com
tags:
- Healthcare
- Finance
- Legal
- Enterprise
- Pharma
- AI Validation
website: https://rocsite.com/
---
