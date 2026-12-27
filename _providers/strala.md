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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/strala/vendors/strala-vendors.yml
  title: ''
  type: Vendors
  url: vendors/strala-vendors.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.strala.ai/
- group: auth
  href: https://artifacts.apis.io/strala/security/strala-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/strala-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/strala/well-known/strala-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/strala-security.txt
- group: agent
  href: https://artifacts.apis.io/strala/well-known/strala-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strala-well-known.yml
- group: other
  href: https://artifacts.apis.io/strala/hosts/strala-hosts.yml
  title: ''
  type: Hosts
  url: hosts/strala-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strala.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://strala.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://strala.ai/media
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.strala.ai/
- group: auth
  href: https://artifacts.apis.io/strala/security/strala-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/strala-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/strala/security/strala-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/strala-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/strala/security/strala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strala-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strala.ai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://strala.ai
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Strala provides AI-native TPA and subrogation services to close claims efficiently, leveraging advanced analytics and automation to streamline the claims process for insurers and third‑party administrators.
image: https://framerusercontent.com/images/xZck0sDYm99lhs32yMumiNAQ5V8.png
layout: provider
modified: '2026-12-17'
name: Strala
nav: Providers
network: true
overview: 'Strala is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Claims, TPA, Subrogation, Insurance, and Risk Management.


  Strala''s developer surface includes documentation and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 16.6
      score: 22.3
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Strala Domain Security
  slug: strala-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Strala Vulnerability Disclosure
  slug: strala-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Strala Trust Center
  slug: strala-trust-center
  summary_line: SOC 2, HIPAA
slug: strala
tags:
- Claims
- TPA
- Subrogation
- Insurance
- Risk Management
- Artificial Intelligence
website: https://strala.ai
---
